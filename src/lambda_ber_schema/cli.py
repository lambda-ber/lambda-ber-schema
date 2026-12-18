"""
Command-line interface for lambda-ber-schema.

Provides ETL commands for loading data from external structural biology repositories.
"""

import json
from pathlib import Path
from typing import Annotated

import requests
import typer
import yaml

import logging

from lambda_ber_schema.loaders import (
    ANLLambdaLoader,
    BatchLoader,
    EMSLLoader,
    CryoETPortalLoader,
    MDRepoLoader,
    PDBLoader,
    ResponseCache,
    SASBDBLoader,
    SimpleScatteringLoader,
    SSRLMXLoader,
)
from lambda_ber_schema.loaders.base import dataset_to_dict

app = typer.Typer(
    name="lambda-ber-schema",
    help="CLI for lambda-ber-schema: multimodal structural biology data",
    no_args_is_help=True,
)

etl_app = typer.Typer(
    help="ETL commands for loading data from external sources")
app.add_typer(etl_app, name="etl")

rocrate_app = typer.Typer(help="LAMBDA Core RO-Crate profile: validate ro-crate-metadata.json")
app.add_typer(rocrate_app, name="rocrate")


def _serialize_dataset(dataset, format: str) -> str:
    """Serialize dataset to requested format."""
    normalized_format = format.lower()
    if normalized_format not in {"json", "yaml"}:
        typer.echo(
            f"Invalid format: {format}. Supported formats are: json, yaml",
            err=True,
        )
        raise typer.Exit(1)

    # Convert Pydantic model to dict, excluding None values
    data = dataset_to_dict(dataset)

    if normalized_format == "json":
        return json.dumps(data, indent=2)
    return yaml.dump(data, default_flow_style=False, sort_keys=False)


def _load_with_error_handling(loader, identifier: str):
    """Load a dataset with friendly error messages and exit codes."""
    return _run_with_error_handling(
        lambda: loader.load(identifier),
        http_error_message=lambda status_msg: (
            f"Error: failed to fetch {identifier} from {loader.source_name}{status_msg}"
        ),
        value_error_message=lambda _exc: (
            f"Error: {identifier} not found or invalid for {loader.source_name}"
        ),
        unexpected_error_message=lambda _exc: (
            f"Error: unexpected failure loading {identifier} from {loader.source_name}"
        ),
    )


def _run_with_error_handling(
    action,
    *,
    http_error_message,
    value_error_message,
    unexpected_error_message,
):
    """Run an action with consistent CLI error handling and exit codes."""
    try:
        return action()
    except requests.HTTPError as exc:
        status = getattr(exc.response, "status_code", None)
        status_msg = f" (HTTP {status})" if status is not None else ""
        typer.echo(
            http_error_message(status_msg),
            err=True,
        )
        raise typer.Exit(1) from exc
    except ValueError as exc:
        typer.echo(
            value_error_message(exc),
            err=True,
        )
        raise typer.Exit(2) from exc
    except Exception as exc:
        typer.echo(
            unexpected_error_message(exc),
            err=True,
        )
        raise typer.Exit(1) from exc


@etl_app.command("cryoet-portal")
def etl_cryoet_portal(
    run: Annotated[str | None, typer.Option("--run", "-r", help="Portal run: 241, RN-241 or 10000/TS_026")] = None,
    metadata: Annotated[Path | None, typer.Option("--metadata", help="Convert a file saved with --raw-output, offline")] = None,
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Dataset output (default: stdout)")] = None,
    format: Annotated[str, typer.Option("--format", "-f", help="yaml or json")] = "yaml",
    raw_output: Annotated[Path | None, typer.Option("--raw-output", help="Save the portal's records as JSON")] = None,
    use_cache: Annotated[bool, typer.Option("--cache/--no-cache", help="Cache the portal's records")] = False,
) -> None:
    """Load one run of the Biohub CryoET Data Portal: metadata only, no images.

    Example: lambda-ber-schema etl cryoet-portal --run 10000/TS_026 --output dataset.yaml
    """
    if (run is None) == (metadata is None):
        raise typer.BadParameter("Specify exactly one of --run and --metadata")
    if format.lower() not in {"yaml", "json"}:
        raise typer.BadParameter("Format must be yaml or json")
    paths = [p.resolve() for p in (metadata, output, raw_output) if p is not None]
    if len(paths) != len(set(paths)):
        raise typer.BadParameter("Input, output and raw-output paths must be distinct")
    loader = CryoETPortalLoader(cache=ResponseCache(enabled=use_cache))
    name = run or str(metadata)
    result = _run_with_error_handling(
        lambda: loader.load(run) if run else loader.convert(json.loads(metadata.read_text())),
        http_error_message=lambda status: f"Error: the CryoET Data Portal request for {name} failed{status}",
        value_error_message=lambda exc: f"Error: {exc}",
        unexpected_error_message=lambda exc: f"Error: could not load {name} ({exc})",
    )
    for warning in result.warnings:
        typer.echo(f"Warning: {warning}", err=True)
    if raw_output:
        raw_output.write_text(json.dumps(result.raw_data, ensure_ascii=False) + "\n")
    content = _serialize_dataset(result.dataset, format)
    if output:
        output.write_text(content)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(content)


@etl_app.command("mdrepo")
def etl_mdrepo(
    entry: Annotated[str | None, typer.Option("--entry", "-e", help="MDRepo accession or numeric ID")] = None,
    metadata: Annotated[Path | None, typer.Option("--metadata", help="Convert an archived API JSON response offline")] = None,
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Dataset output (default: stdout)")] = None,
    format: Annotated[str, typer.Option("--format", "-f", help="yaml or json")] = "yaml",
    raw_output: Annotated[Path | None, typer.Option("--raw-output", help="Save the complete source API JSON")] = None,
) -> None:
    """Import MDRepo metadata without downloading simulation payloads.

    Example: lambda-ber-schema etl mdrepo --entry MDR00021021 --output dataset.yaml
    """
    if (entry is None) == (metadata is None):
        raise typer.BadParameter("Specify exactly one of --entry and --metadata")
    if format.lower() not in {"yaml", "json"}:
        raise typer.BadParameter("Format must be yaml or json")
    paths = [p.resolve() for p in (metadata, output, raw_output) if p is not None]
    if len(paths) != len(set(paths)):
        raise typer.BadParameter("Input, output and raw-output paths must be distinct")
    loader = MDRepoLoader()
    if metadata is not None:
        result = _run_with_error_handling(
            lambda: loader.convert(json.loads(metadata.read_text())),
            http_error_message=lambda status: f"Error reading MDRepo metadata{status}",
            value_error_message=lambda exc: f"Invalid MDRepo metadata: {exc}",
            unexpected_error_message=lambda exc: f"Could not read MDRepo metadata: {exc}",
        )
    else:
        result = _load_with_error_handling(loader, entry)
    for warning in result.warnings:
        typer.echo(f"Warning: {warning}", err=True)
    content = _serialize_dataset(result.dataset, format)
    if output:
        output.write_text(content)
    else:
        typer.echo(content)
    if raw_output:
        raw_output.write_text(json.dumps(result.raw_data, indent=2) + "\n")


@etl_app.command("sasbdb")
def etl_sasbdb(
    entry: Annotated[
        str,
        typer.Option("--entry", "-e",
                     help="SASBDB entry code (e.g., SASDA52)"),
    ],
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache",
                     help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
) -> None:
    """
    Load data from SASBDB (Small Angle Scattering Biological Data Bank).

    Examples:

        lambda-ber-schema etl sasbdb --entry SASDA52

        lambda-ber-schema etl sasbdb --entry SASDA52 --output data.yaml

        lambda-ber-schema etl sasbdb --entry SASDA52 --format json --cache
    """
    # Set up loader with optional cache
    response_cache = ResponseCache(
        cache_dir=cache_dir or Path(".cache"),
        enabled=cache,
    )
    loader = SASBDBLoader(cache=response_cache)

    # Load the entry
    typer.echo(f"Loading SASBDB entry: {entry}", err=True)
    result = _load_with_error_handling(loader, entry)

    # Report warnings
    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    # Serialize output
    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("simplescattering")
def etl_simplescattering(
    dataset: Annotated[
        str,
        typer.Option("--dataset", "-d",
                     help="Simple Scattering dataset code (e.g., xsbhevph)"),
    ],
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache",
                     help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
) -> None:
    """
    Load data from Simple Scattering (SEC-SAXS from SIBYLS beamline).

    Examples:

        lambda-ber-schema etl simplescattering --dataset xsbhevph

        lambda-ber-schema etl simplescattering --dataset xsbhevph --output data.yaml

        lambda-ber-schema etl simplescattering --dataset xsbhevph --format json --cache
    """
    # Set up loader with optional cache
    response_cache = ResponseCache(
        cache_dir=cache_dir or Path(".cache"),
        enabled=cache,
    )
    loader = SimpleScatteringLoader(cache=response_cache)

    # Load the dataset
    typer.echo(f"Loading Simple Scattering dataset: {dataset}", err=True)
    result = _load_with_error_handling(loader, dataset)

    # Report warnings
    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    # Serialize output
    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("pdb")
def etl_pdb(
    entry: Annotated[
        str,
        typer.Option("--entry", "-e", help="PDB entry ID (e.g., 1HHO, 7S4S)"),
    ],
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache",
                     help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
) -> None:
    """
    Load data from PDB (Protein Data Bank).

    Examples:

        lambda-ber-schema etl pdb --entry 1HHO

        lambda-ber-schema etl pdb --entry 7S4S --output data.yaml

        lambda-ber-schema etl pdb --entry 1HHO --format json --cache
    """
    # Set up loader with optional cache
    response_cache = ResponseCache(
        cache_dir=cache_dir or Path(".cache"),
        enabled=cache,
    )
    loader = PDBLoader(cache=response_cache)

    # Load the entry
    typer.echo(f"Loading PDB entry: {entry}", err=True)
    result = _load_with_error_handling(loader, entry)

    # Report warnings
    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    # Serialize output
    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("pdb-coverage")
def etl_pdb_coverage(
    entry: Annotated[
        str,
        typer.Option("--entry", "-e", help="PDB entry ID (e.g., 7ZYI)"),
    ],
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache", help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
) -> None:
    """
    Report how every field RCSB returns for an entry is handled by the PDB loader.

    Counts the entry's fields by disposition (carried in a named slot, carried as a metric,
    derived, reference data, ...) and lists any field pdb_field_map.yaml does not classify.
    Exits 1 if there is one.

    Example:

        lambda-ber-schema etl pdb-coverage --entry 7ZYI
    """
    from lambda_ber_schema.loaders.pdb_coverage import DISPOSITIONS, coverage

    loader = PDBLoader(cache=ResponseCache(cache_dir=cache_dir or Path(".cache"), enabled=cache))
    raw = _run_with_error_handling(
        lambda: loader.fetch(entry),
        http_error_message=lambda status_msg: f"Error: failed to fetch {entry} from pdb{status_msg}",
        value_error_message=lambda _exc: f"Error: {entry} not found in pdb",
        unexpected_error_message=lambda exc: f"Error: unexpected failure fetching {entry}: {exc}",
    )
    report = coverage(raw.by_kind())
    for disposition in DISPOSITIONS:
        typer.echo(f"{disposition:>13}: {report.counts.get(disposition, 0)}")
    unclassified = sum(len(paths) for paths in report.unclassified.values())
    typer.echo(f"{'unclassified':>13}: {unclassified}")
    for kind, paths in sorted(report.unclassified.items()):
        for path in sorted(paths):
            typer.echo(f"  {kind}: {path}")
    if unclassified:
        raise typer.Exit(1)


@etl_app.command("emsl")
def etl_emsl(
    sample: Annotated[
        str,
        typer.Option(
            "--sample",
            "-s",
            help="Sample query text for EMSL transaction search (e.g., apo)",
        ),
    ],
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache",
                     help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
    transaction_id: Annotated[
        int | None,
        typer.Option(
            "--transaction-id",
            "-t",
            help="Optional transaction ID to select from search results",
        ),
    ] = None,
    search_mode: Annotated[
        str,
        typer.Option(
            "--search-mode",
            help="Search mode: like, regex, or fuzzy",
        ),
    ] = "like",
    key_filter: Annotated[
        str | None,
        typer.Option(
            "--key-filter",
            help="Optional sample-key filter (e.g., pncc, short_sample_name)",
        ),
    ] = "pncc",
    exact_match: Annotated[
        bool,
        typer.Option(
            "--exact-match/--partial-match",
            help="Require exact sample match",
        ),
    ] = False,
    similarity_threshold: Annotated[
        float | None,
        typer.Option(
            "--similarity-threshold",
            help="Fuzzy matching threshold (0.0-1.0, fuzzy mode only)",
        ),
    ] = None,
    limit: Annotated[
        int,
        typer.Option(
            "--limit",
            "-n",
            help="Maximum transactions to consider in sample search",
        ),
    ] = 20,
    extract_epu: Annotated[
        bool,
        typer.Option(
            "--extract-epu/--no-extract-epu",
            help=(
                "Extract EPU session metadata from the transaction tar archive. "
                "Requires EMSL_JWT env var (JWT bearer token). "
                "When set, acquisition parameters (magnification, dose, pixel size, etc.) "
                "are added to the ExperimentRun in the output."
            ),
        ),
    ] = False,
    token: Annotated[
        str | None,
        typer.Option(
            "--token",
            help="EMSL JWT bearer token (overrides EMSL_JWT env var)",
            envvar="EMSL_JWT",
            show_default=False,
        ),
    ] = None,
    epu_timeout: Annotated[
        float,
        typer.Option(
            "--epu-timeout",
            help="Seconds to wait for the EMSL download cart to become ready before giving up.",
        ),
    ] = 1800.0,
) -> None:
    """
    Load data from the EMSL public API using sample-search transactions.

    Examples:

        lambda-ber-schema etl emsl --sample apo

        lambda-ber-schema etl emsl --sample apo --transaction-id 3736677

        lambda-ber-schema etl emsl --sample apo --extract-epu --format json

        lambda-ber-schema etl emsl --sample apo --format json --cache
    """
    response_cache = ResponseCache(
        cache_dir=cache_dir or Path(".cache"),
        enabled=cache,
    )
    jwt = token if extract_epu else None
    loader = EMSLLoader(cache=response_cache, jwt_token=jwt, epu_timeout=epu_timeout)

    if extract_epu and not jwt:
        typer.echo(
            "Warning: --extract-epu requested but no JWT token found. "
            "Set EMSL_JWT or use --token. EPU metadata will be skipped.",
            err=True,
        )

    typer.echo(f"Loading EMSL sample query: {sample}", err=True)
    result = _run_with_error_handling(
        lambda: loader.load_by_sample(
            sample_name=sample,
            transaction_id=transaction_id,
            search_mode=search_mode,
            key_filter=key_filter,
            exact_match=exact_match,
            similarity_threshold=similarity_threshold,
            limit=limit,
        ),
        http_error_message=lambda status_msg: (
            f"Error: failed to fetch EMSL data for sample '{sample}'{status_msg}"
        ),
        value_error_message=lambda exc: f"Error: {exc}",
        unexpected_error_message=lambda _exc: (
            f"Error: unexpected failure loading EMSL sample '{sample}'"
        ),
    )

    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("ssrl-mx")
def etl_ssrl_mx(
    snapshot: Annotated[
        Path,
        typer.Option("--snapshot", "-s",
                     help="Path to DCSS snapshot JSON file (from dcss-dump-json)"),
    ],
    metadata: Annotated[
        Path | None,
        typer.Option("--metadata", "-m",
                     help="Path to sample metadata sidecar JSON file"),
    ] = None,
    processing: Annotated[
        Path | None,
        typer.Option("--processing", "-p",
                     help="Path to processing results sidecar JSON file"),
    ] = None,
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
) -> None:
    """
    Load data from SSRL MX beamline (DCSS snapshot + sidecars).

    Only actively collecting runs (status="collecting") are included.

    Supports sidecar files for enriching snapshots:
    - Sample metadata (protein names, organism, UniProt/PDB references)
    - Processing results (autoproc/aimless: space group, unit cell, statistics)

    The beamline is read out of the snapshot's `beamlineID` field, so no
    --beamline option is needed.

    Examples:

        lambda-ber-schema etl ssrl-mx --snapshot snapshot.json

        lambda-ber-schema etl ssrl-mx --snapshot snapshot.json --metadata custom_metadata.json

        lambda-ber-schema etl ssrl-mx --snapshot snapshot.json --output data.yaml --format json
    """
    loader = SSRLMXLoader(
        metadata_file=metadata,
        processing_results_file=processing,
    )

    typer.echo(f"Loading SSRL MX snapshot: {snapshot}", err=True)
    result = _load_with_error_handling(loader, str(snapshot))

    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("anl-lambda")
def etl_anl_lambda(
    experiment: Annotated[
        str | None,
        typer.Option(
            "--experiment",
            "-e",
            help="MX experiment uuid (see: etl list anl-lambda)",
        ),
    ] = None,
    lims: Annotated[
        bool,
        typer.Option(
            "--lims",
            help="Load the whole LIMS export (/api/v1/lims/dataset) as one Dataset",
        ),
    ] = False,
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o",
                     help="Output file path (stdout if not specified)"),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    cache: Annotated[
        bool,
        typer.Option("--cache/--no-cache",
                     help="Enable/disable response caching"),
    ] = False,
    cache_dir: Annotated[
        Path | None,
        typer.Option("--cache-dir", help="Cache directory (default: .cache)"),
    ] = None,
    files: Annotated[
        bool,
        typer.Option(
            "--files/--no-files",
            help="Fetch every diffraction frame of an MX experiment as a DataFile",
        ),
    ] = True,
    api_key: Annotated[
        str | None,
        typer.Option(
            "--api-key",
            help=(
                "ANL LAMBDA API key (overrides ANL_LAMBDA_API_KEY). A key on the command "
                "line shows up in shell history and process listings; prefer the "
                "environment variable or --api-key-file"
            ),
            envvar="ANL_LAMBDA_API_KEY",
            show_default=False,
        ),
    ] = None,
    api_key_file: Annotated[
        Path | None,
        typer.Option(
            "--api-key-file",
            help="File holding the API key (default: ./anl_lambda_token)",
            envvar="ANL_LAMBDA_API_KEY_FILE",
            show_default=False,
        ),
    ] = None,
) -> None:
    """
    Load data from the ANL LAMBDA API (Structural Biology Center, Argonne).

    Needs an API key. Set ANL_LAMBDA_API_KEY or keep the key in ./anl_lambda_token
    (which is gitignored). --api-key also works, but a key given on the command line
    is visible in shell history and process listings.

    Examples:

        lambda-ber-schema etl anl-lambda --experiment e22fc16d-4e38-43f3-ad9b-50eea6b8ac69

        lambda-ber-schema etl anl-lambda --experiment e22fc16d-... --no-files --format json

        lambda-ber-schema etl anl-lambda --lims --output anl_lims.yaml
    """
    if bool(experiment) == lims:
        typer.echo("Error: give exactly one of --experiment UUID or --lims", err=True)
        raise typer.Exit(1)

    response_cache = ResponseCache(
        cache_dir=cache_dir or Path(".cache"),
        enabled=cache,
    )
    loader = ANLLambdaLoader(
        api_key=api_key,
        api_key_file=api_key_file,
        cache=response_cache,
        include_files=files,
    )

    if lims:
        typer.echo("Loading ANL LAMBDA LIMS export", err=True)
        result = _run_with_error_handling(
            loader.load_lims_dataset,
            http_error_message=lambda status_msg: (
                f"Error: failed to fetch the ANL LAMBDA LIMS export{status_msg}"
            ),
            value_error_message=lambda exc: f"Error: {exc}",
            unexpected_error_message=lambda exc: (
                f"Error: unexpected failure loading the ANL LAMBDA LIMS export ({exc})"
            ),
        )
    else:
        typer.echo(f"Loading ANL LAMBDA MX experiment: {experiment}", err=True)
        result = _run_with_error_handling(
            lambda: loader.load(experiment),
            http_error_message=lambda status_msg: (
                f"Error: failed to fetch ANL LAMBDA experiment {experiment}{status_msg}"
            ),
            value_error_message=lambda exc: f"Error: {exc}",
            unexpected_error_message=lambda exc: (
                f"Error: unexpected failure loading ANL LAMBDA experiment {experiment} ({exc})"
            ),
        )

    if result.warnings:
        for warning in result.warnings:
            typer.echo(f"Warning: {warning}", err=True)

    output_str = _serialize_dataset(result.dataset, format)

    if output:
        output.write_text(output_str)
        typer.echo(f"Wrote output to: {output}", err=True)
    else:
        typer.echo(output_str)


@etl_app.command("list")
def etl_list(
    source: Annotated[
        str,
        typer.Argument(
            help="Data source: pdb, sasbdb, simplescattering, emsl, ssrl-mx, anl-lambda, cryoet-portal"),
    ],
    molecular_type: Annotated[
        str | None,
        typer.Option("--type", "-t",
                     help="Molecular type filter (sasbdb only)"),
    ] = None,
    method: Annotated[
        str | None,
        typer.Option(
            "--method", "-m", help="Experimental method filter (pdb only: X-RAY, EM, NMR)"),
    ] = None,
    sample: Annotated[
        str | None,
        typer.Option("--sample", "-s", help="Sample query (emsl only)"),
    ] = None,
    directory: Annotated[
        Path | None,
        typer.Option("--directory", "-d",
                     help="Directory to search for snapshots (ssrl-mx only)"),
    ] = None,
    protein_name: Annotated[
        str | None,
        typer.Option("--protein-name",
                     help="Protein name, partial match (anl-lambda only)"),
    ] = None,
    pi_name: Annotated[
        str | None,
        typer.Option("--pi-name",
                     help="Principal investigator name, partial match (anl-lambda only)"),
    ] = None,
    dataset_id: Annotated[
        int | None,
        typer.Option("--dataset",
                     help="Portal dataset number whose runs to list (cryoet-portal only)"),
    ] = None,
    limit: Annotated[
        int,
        typer.Option("--limit", "-n",
                     help="Maximum number of entries to list"),
    ] = 20,
) -> None:
    """
    List available entries from a data source.

    Examples:

        lambda-ber-schema etl list sasbdb

        lambda-ber-schema etl list sasbdb --type protein --limit 10

        lambda-ber-schema etl list simplescattering --limit 5

        lambda-ber-schema etl list pdb --method X-RAY --limit 10

        lambda-ber-schema etl list emsl --sample apo --limit 10

        lambda-ber-schema etl list ssrl-mx --directory /path/to/snapshots

        lambda-ber-schema etl list anl-lambda --protein-name kinase --limit 10

        lambda-ber-schema etl list cryoet-portal --dataset 10000
    """
    source_lower = source.lower()

    if source_lower == "sasbdb":
        loader = SASBDBLoader()
        entries = loader.list_entries(
            molecular_type=molecular_type, limit=limit)
    elif source_lower == "simplescattering":
        loader = SimpleScatteringLoader()
        entries = loader.list_entries(limit=limit)
    elif source_lower == "pdb":
        loader = PDBLoader()
        entries = loader.list_entries(experimental_method=method, limit=limit)
    elif source_lower == "emsl":
        if not sample:
            typer.echo(
                "Error: --sample is required when listing EMSL entries",
                err=True,
            )
            raise typer.Exit(1)
        loader = EMSLLoader()
        entries = _run_with_error_handling(
            lambda: loader.list_entries(sample_name=sample, limit=limit),
            http_error_message=lambda status_msg: (
                f"Error: failed to fetch EMSL entries for sample '{sample}'{status_msg}"
            ),
            value_error_message=lambda exc: f"Error: {exc}",
            unexpected_error_message=lambda _exc: (
                f"Error: unexpected failure listing EMSL entries for sample '{sample}'"
            ),
        )
    elif source_lower == "ssrl-mx":
        loader = SSRLMXLoader()
        entries = loader.list_entries(directory=directory)
        if limit:
            entries = entries[:limit]
    elif source_lower == "anl-lambda":
        loader = ANLLambdaLoader()
        entries = _run_with_error_handling(
            lambda: loader.list_entries(
                protein_name=protein_name, pi_name=pi_name, limit=limit
            ),
            http_error_message=lambda status_msg: (
                f"Error: failed to list ANL LAMBDA experiments{status_msg}"
            ),
            value_error_message=lambda exc: f"Error: {exc}",
            unexpected_error_message=lambda exc: (
                f"Error: unexpected failure listing ANL LAMBDA experiments ({exc})"
            ),
        )
    elif source_lower == "cryoet-portal":
        loader = CryoETPortalLoader()
        entries = _run_with_error_handling(
            lambda: loader.list_entries(dataset_id=dataset_id, limit=limit),
            http_error_message=lambda status_msg: (
                f"Error: failed to list CryoET Data Portal runs{status_msg}"
            ),
            value_error_message=lambda exc: f"Error: {exc}",
            unexpected_error_message=lambda exc: (
                f"Error: unexpected failure listing CryoET Data Portal runs ({exc})"
            ),
        )
    else:
        typer.echo(
            f"Unknown source: {source}. Available: pdb, sasbdb, simplescattering, emsl, "
            "ssrl-mx, anl-lambda, cryoet-portal",
            err=True,
        )
        raise typer.Exit(1)

    typer.echo(f"Found {len(entries)} entries:")
    for code in entries:
        typer.echo(f"  {code}")


@etl_app.command("dump-simplescattering")
def etl_dump_simplescattering(
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o",
                     help="Directory to save output files"),
    ],
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n",
                     help="Maximum entries to load (default: all)"),
    ] = None,
    rate: Annotated[
        float,
        typer.Option("--rate", "-r",
                     help="Requests per second (default: 2.0)"),
    ] = 2.0,
    workers: Annotated[
        int,
        typer.Option("--workers", "-w",
                     help="Concurrent workers (default: 1)"),
    ] = 1,
    retry_failed: Annotated[
        bool,
        typer.Option("--retry-failed", help="Retry previously failed entries"),
    ] = False,
) -> None:
    """
    Dump all Simple Scattering datasets to a directory.

    Creates one file per dataset in the output directory. Supports resume -
    if interrupted, run again to continue from where it left off.

    Examples:

        # Load all Simple Scattering datasets
        lambda-ber-schema etl dump-simplescattering --output-dir ./simplescattering_dump

        # Load first 50 datasets for testing
        lambda-ber-schema etl dump-simplescattering --output-dir ./ss_test --limit 50

        # Resume after interruption
        lambda-ber-schema etl dump-simplescattering --output-dir ./simplescattering_dump

        # Retry failed datasets
        lambda-ber-schema etl dump-simplescattering --output-dir ./simplescattering_dump --retry-failed
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(output_dir / "batch.log"),
        ],
    )

    loader = SimpleScatteringLoader()
    batch = BatchLoader(
        loader=loader,
        output_dir=output_dir,
        requests_per_second=rate,
        max_workers=workers,
    )

    if retry_failed:
        typer.echo("Retrying failed entries...", err=True)
        result = batch.retry_failed(format=format)
        typer.echo(f"Retry complete: {result}", err=True)
    else:
        typer.echo(
            f"Starting Simple Scattering dump to {output_dir}...", err=True)
        typer.echo(f"Rate limit: {rate} req/sec, Workers: {workers}", err=True)
        if limit:
            typer.echo(f"Limit: {limit} entries", err=True)

        result = batch.load_all(format=format, limit=limit)
        typer.echo(f"Complete: {result}", err=True)


@etl_app.command("dump-pdb")
def etl_dump_pdb(
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o",
                     help="Directory to save output files"),
    ],
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    method: Annotated[
        str | None,
        typer.Option("--method", "-m",
                     help="Filter by method (X-RAY, EM, NMR)"),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n",
                     help="Maximum entries to load (default: all)"),
    ] = None,
    rate: Annotated[
        float,
        typer.Option("--rate", "-r",
                     help="Requests per second (default: 2.0)"),
    ] = 2.0,
    workers: Annotated[
        int,
        typer.Option("--workers", "-w",
                     help="Concurrent workers (default: 1)"),
    ] = 1,
    retry_failed: Annotated[
        bool,
        typer.Option("--retry-failed", help="Retry previously failed entries"),
    ] = False,
) -> None:
    """
    Dump all PDB entries to a directory.

    Creates one file per entry in the output directory. Supports resume -
    if interrupted, run again to continue from where it left off.

    Examples:

        # Load all PDB entries (will take many hours)
        lambda-ber-schema etl dump-pdb --output-dir ./pdb_dump

        # Load only X-ray structures
        lambda-ber-schema etl dump-pdb --output-dir ./pdb_xray --method X-RAY

        # Load first 100 entries for testing
        lambda-ber-schema etl dump-pdb --output-dir ./pdb_test --limit 100

        # Resume after interruption
        lambda-ber-schema etl dump-pdb --output-dir ./pdb_dump

        # Retry failed entries
        lambda-ber-schema etl dump-pdb --output-dir ./pdb_dump --retry-failed
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(output_dir / "batch.log"),
        ],
    )

    # Create loader
    loader = PDBLoader()
    batch = BatchLoader(
        loader=loader,
        output_dir=output_dir,
        requests_per_second=rate,
        max_workers=workers,
    )

    if retry_failed:
        typer.echo("Retrying failed entries...", err=True)
        result = batch.retry_failed(format=format)
        typer.echo(f"Retry complete: {result}", err=True)
    else:
        # Build filters
        filters = {}
        if method:
            filters["experimental_method"] = method

        typer.echo(f"Starting PDB dump to {output_dir}...", err=True)
        typer.echo(f"Rate limit: {rate} req/sec, Workers: {workers}", err=True)
        if limit:
            typer.echo(f"Limit: {limit} entries", err=True)
        if method:
            typer.echo(f"Filter: method={method}", err=True)

        result = batch.load_all(format=format, limit=limit, **filters)
        typer.echo(f"Complete: {result}", err=True)


@etl_app.command("dump-sasbdb")
def etl_dump_sasbdb(
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o",
                     help="Directory to save output files"),
    ],
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    molecular_type: Annotated[
        str | None,
        typer.Option(
            "--type", "-t", help="Filter by molecular type (protein, rna, dna, heterocomplex)"),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n",
                     help="Maximum entries to load (default: all)"),
    ] = None,
    rate: Annotated[
        float,
        typer.Option("--rate", "-r",
                     help="Requests per second (default: 2.0)"),
    ] = 2.0,
    workers: Annotated[
        int,
        typer.Option("--workers", "-w",
                     help="Concurrent workers (default: 1)"),
    ] = 1,
    retry_failed: Annotated[
        bool,
        typer.Option("--retry-failed", help="Retry previously failed entries"),
    ] = False,
) -> None:
    """
    Dump all SASBDB entries to a directory.

    Creates one file per entry in the output directory. Supports resume -
    if interrupted, run again to continue from where it left off.

    Examples:

        # Load all SASBDB entries (~2k entries, ~30 min)
        lambda-ber-schema etl dump-sasbdb --output-dir ./sasbdb_dump

        # Load only protein entries
        lambda-ber-schema etl dump-sasbdb --output-dir ./sasbdb_protein --type protein

        # Load first 50 entries for testing
        lambda-ber-schema etl dump-sasbdb --output-dir ./sasbdb_test --limit 50

        # Resume after interruption
        lambda-ber-schema etl dump-sasbdb --output-dir ./sasbdb_dump

        # Retry failed entries
        lambda-ber-schema etl dump-sasbdb --output-dir ./sasbdb_dump --retry-failed
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(output_dir / "batch.log"),
        ],
    )

    # Create loader
    loader = SASBDBLoader()
    batch = BatchLoader(
        loader=loader,
        output_dir=output_dir,
        requests_per_second=rate,
        max_workers=workers,
    )

    if retry_failed:
        typer.echo("Retrying failed entries...", err=True)
        result = batch.retry_failed(format=format)
        typer.echo(f"Retry complete: {result}", err=True)
    else:
        # Build filters
        filters = {}
        if molecular_type:
            filters["molecular_type"] = molecular_type

        typer.echo(f"Starting SASBDB dump to {output_dir}...", err=True)
        typer.echo(f"Rate limit: {rate} req/sec, Workers: {workers}", err=True)
        if limit:
            typer.echo(f"Limit: {limit} entries", err=True)
        if molecular_type:
            typer.echo(f"Filter: type={molecular_type}", err=True)

        result = batch.load_all(format=format, limit=limit, **filters)
        typer.echo(f"Complete: {result}", err=True)


@etl_app.command("dump-anl-lambda")
def etl_dump_anl_lambda(
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", "-o",
                     help="Directory to save output files"),
    ],
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    protein_name: Annotated[
        str | None,
        typer.Option("--protein-name", help="Protein name filter, partial match"),
    ] = None,
    pi_name: Annotated[
        str | None,
        typer.Option("--pi-name", help="Principal investigator filter, partial match"),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n",
                     help="Maximum experiments to load (default: all)"),
    ] = None,
    rate: Annotated[
        float,
        typer.Option("--rate", "-r",
                     help="Requests per second (default: 2.0)"),
    ] = 2.0,
    workers: Annotated[
        int,
        typer.Option("--workers", "-w",
                     help="Concurrent workers (default: 1)"),
    ] = 1,
    files: Annotated[
        bool,
        typer.Option(
            "--files/--no-files",
            help="Fetch every diffraction frame of each experiment as a DataFile",
        ),
    ] = True,
    retry_failed: Annotated[
        bool,
        typer.Option("--retry-failed", help="Retry previously failed entries"),
    ] = False,
    api_key: Annotated[
        str | None,
        typer.Option(
            "--api-key",
            help=(
                "ANL LAMBDA API key (overrides ANL_LAMBDA_API_KEY). A key on the command "
                "line shows up in shell history and process listings; prefer the "
                "environment variable or --api-key-file"
            ),
            envvar="ANL_LAMBDA_API_KEY",
            show_default=False,
        ),
    ] = None,
    api_key_file: Annotated[
        Path | None,
        typer.Option(
            "--api-key-file",
            help="File holding the API key (default: ./anl_lambda_token)",
            envvar="ANL_LAMBDA_API_KEY_FILE",
            show_default=False,
        ),
    ] = None,
) -> None:
    """
    Dump every ANL LAMBDA MX experiment that has images to a directory.

    One file per experiment. Supports resume: run again after an interruption to
    continue. The LIMS export is a single Dataset; get it with `etl anl-lambda --lims`.

    Examples:

        lambda-ber-schema etl dump-anl-lambda --output-dir ./anl_dump

        lambda-ber-schema etl dump-anl-lambda --output-dir ./anl_dump --pi-name Joachimiak

        lambda-ber-schema etl dump-anl-lambda --output-dir ./anl_dump --retry-failed
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(output_dir / "batch.log"),
        ],
    )

    loader = ANLLambdaLoader(api_key=api_key, api_key_file=api_key_file, include_files=files)
    batch = BatchLoader(
        loader=loader,
        output_dir=output_dir,
        requests_per_second=rate,
        max_workers=workers,
    )

    if retry_failed:
        typer.echo("Retrying failed entries...", err=True)
        result = batch.retry_failed(format=format)
        typer.echo(f"Retry complete: {result}", err=True)
    else:
        filters = {}
        if protein_name:
            filters["protein_name"] = protein_name
        if pi_name:
            filters["pi_name"] = pi_name

        typer.echo(f"Starting ANL LAMBDA dump to {output_dir}...", err=True)
        typer.echo(f"Rate limit: {rate} req/sec, Workers: {workers}", err=True)
        if limit:
            typer.echo(f"Limit: {limit} experiments", err=True)
        if filters:
            typer.echo(f"Filters: {filters}", err=True)

        result = batch.load_all(format=format, limit=limit, **filters)
        typer.echo(f"Complete: {result}", err=True)


@app.command()
def version() -> None:
    """Show version information."""
    try:
        from importlib.metadata import version as get_version

        v = get_version("lambda-ber-schema")
    except Exception:
        v = "unknown"

    typer.echo(f"lambda-ber-schema {v}")


@etl_app.command("dump-ssrl-mx")
def etl_dump_ssrl_mx(
    snapshots_dir: Annotated[
        Path,
        typer.Option(
            "--snapshots-dir",
            "-i",
            help="Directory containing DCSS snapshot .json files",
        ),
    ],
    output_dir: Annotated[
        Path,
        typer.Option(
            "--output-dir",
            "-o",
            help="Directory to save converted Dataset YAMLs/JSON",
        ),
    ],
    metadata: Annotated[
        Path | None,
        typer.Option(
            "--metadata",
            "-m",
            help="Sample-metadata sidecar JSON (protein names, study UUIDs, etc.)",
        ),
    ] = None,
    processing: Annotated[
        Path | None,
        typer.Option(
            "--processing",
            "-p",
            help="Processing-results sidecar JSON (autoproc statistics + output files)",
        ),
    ] = None,
    format: Annotated[
        str,
        typer.Option("--format", "-f", help="Output format: yaml or json"),
    ] = "yaml",
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", help="Maximum snapshots to convert"),
    ] = None,
    skip_existing: Annotated[
        bool,
        typer.Option(
            "--skip-existing/--overwrite",
            help="Skip snapshots whose output already exists (acts as resume)",
        ),
    ] = True,
) -> None:
    """
    Dump every DCSS snapshot under --snapshots-dir into a converted Dataset file.

    Pure filesystem ETL (no HTTP), so BatchLoader's rate-limiting/concurrency
    plumbing isn't useful here -- this is a simple sequential loop that re-runs
    cheaply. Outputs are named ``Dataset-ssrl-mx-<snapshot-stem>.{yaml,json}``.

    Examples:

        # Convert every snapshot in a directory
        lambda-ber-schema etl dump-ssrl-mx \\
            -i tests/data/raw/beamline-snapshots \\
            -o ./ssrl_mx_dump

        # With sidecars for sample + processing enrichment
        lambda-ber-schema etl dump-ssrl-mx \\
            -i tests/data/raw/beamline-snapshots \\
            -o ./ssrl_mx_dump \\
            -m tests/loaders/fixtures/ssrl/sample_metadata.json \\
            -p tests/loaders/fixtures/ssrl/processing_results.json

        # Re-run from scratch (overwrite any existing output files)
        lambda-ber-schema etl dump-ssrl-mx -i ./snapshots -o ./out --overwrite
    """
    if not snapshots_dir.is_dir():
        typer.echo(f"Error: --snapshots-dir not found: {snapshots_dir}", err=True)
        raise typer.Exit(1)

    snapshots = sorted(snapshots_dir.glob("*.json"))
    if limit is not None:
        snapshots = snapshots[:limit]

    if not snapshots:
        typer.echo(f"No *.json snapshots in {snapshots_dir}", err=True)
        raise typer.Exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)
    ext = "json" if format.lower() == "json" else "yaml"

    loader = SSRLMXLoader(
        metadata_file=metadata,
        processing_results_file=processing,
    )

    typer.echo(
        f"Converting {len(snapshots)} snapshot(s) → {output_dir}",
        err=True,
    )

    succeeded = 0
    skipped = 0
    failed = 0
    for snap in snapshots:
        out_path = output_dir / f"Dataset-ssrl-mx-{snap.stem}.{ext}"
        if skip_existing and out_path.exists():
            skipped += 1
            continue
        try:
            result = loader.load(str(snap))
            out_path.write_text(_serialize_dataset(result.dataset, format))
            succeeded += 1
            for w in result.warnings:
                typer.echo(f"  {snap.name}: {w}", err=True)
        except Exception as exc:
            failed += 1
            typer.echo(f"  {snap.name}: FAILED ({type(exc).__name__}: {exc})", err=True)

    typer.echo(
        f"Complete: {succeeded} succeeded, {skipped} skipped, {failed} failed",
        err=True,
    )
    if failed:
        raise typer.Exit(1)


@rocrate_app.command("validate")
def rocrate_validate(
    paths: Annotated[
        list[Path],
        typer.Argument(
            help="One or more ro-crate-metadata.json files, or crate directories containing one",
            show_default=False,
        ),
    ],
    schema: Annotated[
        Path | None,
        typer.Option(
            "--schema",
            help=(
                "JSON Schema to validate against, generated with --top-class "
                "ROCrateMetadataDocument. Defaults to the copy shipped in the package."
            ),
        ),
    ] = None,
    layer: Annotated[
        list[str] | None,
        typer.Option(
            "--layer",
            help="Run only these layers (document, entity, graph). Repeatable. Default: all.",
        ),
    ] = None,
    output_json: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Emit a single JSON array with one report per crate instead of text",
        ),
    ] = False,
    quiet: Annotated[
        bool, typer.Option("--quiet", "-q", help="Print nothing; the exit code is the verdict")
    ] = False,
) -> None:
    """Check a crate against the LAMBDA Core RO-Crate profile.

    Runs the three validation layers of the profile: document shape, per-entity closed-class
    checks, and the cross-entity graph rules. Exit code 0 when every crate conforms, 1 when any
    does not, and 2 when a path does not exist, a crate could not be read, or the schema could
    not be loaded.
    """
    from lambda_ber_schema.rocrate import LAYERS, SchemaNotAvailable, load_schema, validate_path

    layers = tuple(layer) if layer else LAYERS
    unknown = sorted(set(layers) - set(LAYERS))
    if unknown:
        typer.echo(f"Error: unknown layer(s) {unknown}; choose from {', '.join(LAYERS)}", err=True)
        raise typer.Exit(2)

    try:
        json_schema = load_schema(schema)
    except (SchemaNotAvailable, OSError, json.JSONDecodeError) as exc:
        typer.echo(f"Error: could not load the profile schema: {exc}", err=True)
        raise typer.Exit(2)

    failed = False
    unreadable = False
    reports = []
    for path in paths:
        try:
            report = validate_path(path, json_schema, layers=layers)
        except OSError as exc:
            typer.echo(f"Error: {exc}", err=True)
            unreadable = True
            continue
        if not report.ok:
            failed = True
        reports.append(report)
        if quiet or output_json:
            continue
        if report.ok:
            typer.echo(f"{report.source}: conformant")
        else:
            typer.echo(f"{report.source}: {len(report.findings)} finding(s)")
            for finding in report.findings:
                typer.echo(f"  {finding}")

    if output_json and not quiet:
        typer.echo(json.dumps([r.to_dict() for r in reports], indent=2))
    if unreadable:
        raise typer.Exit(2)
    if failed:
        raise typer.Exit(1)


def main() -> None:
    """Entry point for the CLI."""
    app()


if __name__ == "__main__":
    main()
