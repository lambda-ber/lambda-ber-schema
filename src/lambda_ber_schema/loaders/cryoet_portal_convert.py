"""
Turn the CryoET Data Portal's records of one run into the tables of a Dataset.

Nothing here uses the network: :class:`RunBuilder` takes the rows that
:meth:`~lambda_ber_schema.loaders.cryoet_portal.CryoETPortalLoader.fetch` returned. What each field
becomes is written in ``cryoet_portal_field_map.yaml``.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import PurePosixPath
from typing import Any, Iterable

from lambda_ber_schema.loaders.base import uniprot_curie
from lambda_ber_schema.loaders.cryoet_portal_fields import field_map, schema_name
from lambda_ber_schema.pydantic import FileFormatEnum

SITE_URL = "https://cryoetdataportal.czscience.com"

#: Text the portal's records use to say that nothing was recorded.
_ABSENT = {"", "0", "none", "unknown", "not_reported", "not reported", "undefined", "required", "n/a"}

#: Portal sample types that are cells here, since sample_type is a one-word summary; the portal's
#: own word goes in additional_properties.
_SAMPLE_TYPES = {"primary_cell_culture": "cell", "cell_line": "cell"}
_MAKERS = {"TFS": "Thermo Fisher Scientific", "SIMULATED": "Simulated microscope"}

#: Which ontologies fit each Sample slot. Anything else stays in additional_properties.
_SAMPLE_TERMS = (
    ("tissueId", "anatomy", {"UBERON", "BTO", "WBbt"}),
    ("cellTypeId", "cell_type", {"CL"}),
    ("cellStrainId", "strain_or_cell_line", {"NCBITaxon", "CVCL"}),
    ("cellComponentId", "cellular_component", {"GO"}),
    ("developmentStageOntologyId", "development_stage", {"HsapDv", "MmusDv", "WBls", "UBERON"}),
    ("diseaseOntologyId", "condition", {"MONDO", "PATO"}),
)
_OBJECT_PREFIXES = {"GO", "CL", "UBERON", "CHEBI", "CDPO", "uniprot", "pdb"}

_EXTENSIONS = {"zarr": "ome_zarr", "tif": "tiff", "rawtlt": "tlt"}
_FILE_FORMATS = {value.value for value in FileFormatEnum}
#: Searched for anywhere in the text, since an ORCID can come as a bare number or a web address.
_ORCID = re.compile(r"\d{4}-\d{4}-\d{4}-\d{3}[0-9X]")
_ROR = re.compile(r"^(?:https?://)?(?:ror\.org/)?(0[a-z0-9]{8})$")
_DOI = re.compile(r"^(?:doi:|https?://(?:dx\.)?doi\.org/)?(10\.\d{4,9}/\S+)$", re.IGNORECASE)


# ---- small conversions -----------------------------------------------------------------------


def _text(value: Any) -> str | None:
    """Text as given, or None where the portal's words mean nothing was recorded."""
    if value is None or str(value).strip().lower() in _ABSENT:
        return None
    return str(value).strip()


def _day(value: str | None) -> str | None:
    """The date of a timestamp; the portal records days, with the time always midnight."""
    return value[:10] if value else None


def _quantity(value: float | None, unit: str) -> dict | None:
    return None if value is None else {"numeric_value": value, "unit": unit}


def _slug(text: str) -> str:
    """
    A name as part of an identifier.

    A name with no Latin letters gets the first 8 digits of its digest instead. Two names could share
    those, but the chance is about one in four billion for any pair.
    """
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^A-Za-z0-9]+", "-", plain).strip("-").lower()
    return slug or hashlib.sha256(text.encode()).hexdigest()[:8]


def _split(value: Any) -> list[str]:
    return [part for part in (_text(p) for p in str(value or "").split(",")) if part]


def _matrix(rows: list[list[float]], size: int) -> dict:
    """
    A nested list as the schema's named cells.

    Example:
        >>> _matrix([[1, 2], [3, 4]], 2)
        {'m11': 1, 'm12': 2, 'm21': 3, 'm22': 4}
    """
    if len(rows) != size or any(len(row) != size for row in rows):
        raise ValueError(f"Expected a {size}x{size} matrix, got {rows!r}")
    return {f"m{r + 1}{c + 1}": rows[r][c] for r in range(size) for c in range(size)}


def _nested(text: str) -> list:
    """
    The portal's text for a matrix, {{1,0},{0,1}}, as nested lists. Square brackets work too, also mixed.

    Example:
        >>> _nested("{{1,0},{0,1}}"), _nested("[[1, 0], [0, 1]]")
        ([[1, 0], [0, 1]], [[1, 0], [0, 1]])
        >>> _nested("[{1,0},{0,1}]")
        [[1, 0], [0, 1]]
    """
    if not re.fullmatch(r"[\s\d.,eE+{}\[\]-]+", text):
        raise ValueError(f"Expected a matrix such as {{{{1,0}},{{0,1}}}}, got {text!r}")
    return json.loads(text.replace("{", "[").replace("}", "]"))


def tilting_scheme(text: str | None) -> str | None:
    """
    The enum value for the portal's free-text tilt scheme, or None when the words do not say.

    Example:
        >>> tilting_scheme("Dose symmetric from lamella pre-tilt")
        'dose_symmetric'
        >>> tilting_scheme("starting tilt to max then min"), tilting_scheme("bi-directional")
        ('bidirectional', 'bidirectional')
        >>> tilting_scheme("min to max tilt"), tilting_scheme("simulated")
        ('linear', None)
        >>> tilting_scheme(None), tilting_scheme("")
        (None, None)
    """
    words = re.sub(r"[-_ ]+", "", (text or "").lower())
    if "dosesymmetric" in words:
        return "dose_symmetric"
    if "bidirectional" in words or words == "startingtilttomaxthenmin":
        return "bidirectional"
    if words in ("mintomaxtilt", "maxtomintilt", "unidirectional"):
        return "linear"
    return None


def object_curie(identifier: str | None) -> str | None:
    """
    An annotated object's identifier with this schema's prefixes, or None if it is not a known kind.

    Example:
        >>> object_curie("UniProtKB:P10537"), object_curie("PDB-7BLG"), object_curie("GO:0016020")
        ('uniprot:P10537', 'pdb:7BLG', 'GO:0016020')
        >>> object_curie("not_reported") is None
        True
    """
    identifier = _text(identifier)
    if not identifier:
        return None
    if match := re.fullmatch(r"PDB[-:]([0-9A-Za-z]{4})", identifier, re.IGNORECASE):
        return f"pdb:{match[1].upper()}"
    prefix, _, local = identifier.partition(":")
    if prefix.lower() in ("uniprot", "uniprotkb"):
        return uniprot_curie(local)
    return identifier if prefix in _OBJECT_PREFIXES and local else None


def _file_format(path: str) -> str:
    """The format a file name ends in, or other. RunBuilder.file reports the others, not this function."""
    extension = PurePosixPath(path).suffix.lower().lstrip(".")
    extension = _EXTENSIONS.get(extension, extension)
    return extension if extension in _FILE_FORMATS else "other"


# ---- one run ---------------------------------------------------------------------------------


class RunBuilder:
    """Builds the tables of one Dataset from one run's rows."""

    base = "lambda:cryoet_portal"

    def __init__(self, raw: dict[str, list[dict]]):
        self.raw = raw
        self.run = raw["Run"][0]
        self.source = raw["Dataset"][0]
        self.run_id = f"{self.base}/run/{self.run['id']}"
        self.study_id = f"{self.base}/dataset/{self.source['id']}"
        self.sample_id = f"{self.study_id}/sample"
        self.experiment_id = f"{self.run_id}/experiment"
        self.code = f"DS-{self.source['id']}"
        self.tables: dict[str, list[dict]] = defaultdict(list)
        self.added: set[str] = set()
        self.warnings: list[str] = []
        self.left_out: Counter[str] = Counter()
        #: ORCID of each dataset author, by name
        self.orcids = {
            row["name"].strip(): match[0]
            for row in self.rows("DatasetAuthor")
            if (match := _ORCID.search(row.get("orcid") or ""))
        }
        #: DataFile id of each frame, filled by tilt_series
        self.frame_files: dict[int, str | None] = {}
        #: TiltSeries id of each alignment, filled by alignments and read by tomograms and place
        self.series_of: dict[int, str] = {}

    # ---- helpers -------------------------------------------------------------------------

    def rows(self, record: str, **match: Any) -> list[dict]:
        return [r for r in self.raw.get(record, []) if all(r.get(k) == v for k, v in match.items())]

    def add_once(self, table: str, row: dict) -> bool:
        """Add a row that several records can lead to; False if its id is already there."""
        if row["id"] in self.added:
            return False
        self.added.add(row["id"])
        self.tables[table].append(row)
        return True

    @staticmethod
    def property(target: dict, record: str, name: str, value: Any) -> None:
        """Keep a value with no named slot, keyed by the portal's name for it."""
        text = str(value).lower() if isinstance(value, bool) else _day(value) if name.endswith("Date") else _text(value)
        if text is None:
            return
        label = f"{record}.{schema_name(name)}"
        target.setdefault("additional_properties", []).append(
            {"attribute": {"id": f"cdp:{label}", "label": label}, "value": text}
        )

    def properties(self, target: dict, record: str, row: dict) -> None:
        """Keep every field the map sends to additional_properties."""
        for name, rule in field_map()[record].items():
            if rule.disposition == "property":
                self.property(target, record, name, row.get(name))

    def file(self, owner: str, kind: str, path: str | None, data_type: str,
             size: float | None = None, file_format: str | None = None,
             description: str | None = None) -> str | None:
        """A DataFile row for a path, and its id; None when there is no path."""
        if not (path := _text(path)):
            return None
        file_id = f"{owner}/file/{kind}"
        file_format = file_format or _file_format(path)
        if file_format == "other":
            extension = PurePosixPath(path).suffix or "no extension"
            self.left_out[f"Files of a type the schema has no format for ({extension}), kept as other"] += 1
        self.tables["data_files"].append({
            "id": file_id,
            "file_name": PurePosixPath(path).name,
            "file_format": file_format,
            "file_size_bytes": _quantity(size, "bytes") if size else None,
            "data_type": data_type,
            "storage_uri": path,
            "related_entity": owner,
            "description": description,
        })
        return file_id

    def person(self, row: dict) -> str:
        """The id of the Person for an author row, adding the person the first time they appear."""
        name = row["name"].strip()
        match = _ORCID.search(row.get("orcid") or "")
        orcid = match[0] if match else self.orcids.get(name)
        person_id = f"{self.base}/person/{orcid}" if orcid else f"{self.study_id}/person/{_slug(name)}"
        ror = _ROR.match(_text(row.get("affiliationIdentifier")) or "")
        added = self.add_once("persons", {
            "id": person_id,
            "title": name,
            "full_name": name,
            "orcid": f"https://orcid.org/{orcid}" if orcid else None,
            "affiliation": _text(row.get("affiliationName")),
            "affiliation_ror": f"https://ror.org/{ror[1]}" if ror else None,
        })
        if added and not orcid:
            self.left_out["People with no ORCID, told apart by the spelling of their names"] += 1
        return person_id

    def authors(self, table: str, key: str, owner: str, rows: Iterable[dict]) -> None:
        for row in sorted(rows, key=lambda r: (r["authorListOrder"] is None, r["authorListOrder"])):
            self.tables[table].append({
                key: owner,
                "person_id": self.person(row),
                "role": "author",
                "author_position": row["authorListOrder"],
                "corresponding": row["correspondingAuthorStatus"],
                "primary_author": row["primaryAuthorStatus"],
            })

    # ---- the whole dataset -----------------------------------------------------------------

    def build(self) -> dict:
        # The order matters: alignments fills series_of, which tomograms and annotations read.
        self.study()
        self.sample()
        self.experiment()
        self.tilt_series()
        self.alignments()
        self.tomograms()
        self.annotations()
        self.warnings.extend(f"{what}: {count}" for what, count in self.left_out.items())
        organism = _text(self.source["organismName"])
        return {
            "id": self.run_id,
            "title": f"{self.source['title']}, run {self.run['name']}",
            "description": f"Metadata of one run of the Biohub CryoET Data Portal, {SITE_URL}/runs/{self.run['id']}",
            "keywords": ["cryo-electron tomography", "CryoET Data Portal", *([organism] if organism else [])],
            "deposition_date": _day(self.source["depositionDate"]),
            "release_date": _day(self.source["releaseDate"]),
            "last_revision_date": _day(self.source["lastModifiedDate"]),
            **self.tables,
        }

    def study(self) -> None:
        references = [{
            "database_name": "cryoet_portal",
            "database_id": self.code,
            "database_url": f"{SITE_URL}/datasets/{self.source['id']}",
            "description": "Portal dataset",
        }]
        if deposition := self.source["depositionId"]:
            references.append({
                "database_name": "cryoet_portal",
                "database_id": f"CZCDP-{deposition}",
                "database_url": f"{SITE_URL}/depositions/{deposition}",
                "description": "Portal deposition that added the dataset",
            })
        entries = _split(self.source["relatedDatabaseEntries"])
        for item in _split(self.source["datasetPublications"]):
            if not (match := _DOI.match(item)):
                entries.append(item)
                continue
            doi = f"doi:{match[1]}"
            if self.add_once("publications", {"id": doi, "doi": doi}):
                self.tables["study_publication_associations"].append(
                    {"study_id": self.study_id, "publication_id": doi})
        for entry in dict.fromkeys(entries):
            prefix, _, local = entry.partition("-")
            name = {"EMPIAR": "empiar", "EMD": "emdb", "PDB": "pdb"}.get(prefix.upper(), "other")
            references.append({"database_name": name, "database_id": local if name == "pdb" else entry})
        self.tables["studies"].append({
            "id": self.study_id,
            "title": self.source["title"],
            "description": _text(self.source["description"]),
            "database_cross_references": references,
        })
        self.authors("study_person_associations", "study_id", self.study_id, self.rows("DatasetAuthor"))
        for row in self.rows("DatasetFunding"):
            if not (name := _text(row["fundingAgencyName"])):
                continue
            organization = f"{self.base}/organization/{_slug(name)}"
            self.add_once("organizations", {"id": organization, "title": name, "organization_type": "funding_agency"})
            self.tables["study_organization_associations"].append({
                "study_id": self.study_id, "organization_id": organization,
                "role": "funder", "award_number": _text(row["grantId"]),
            })

    def sample(self) -> None:
        source = self.source
        kind = source["sampleType"] or "other"
        sample: dict[str, Any] = {
            "id": self.sample_id,
            "title": f"Sample of portal dataset {self.code}",
            "sample_code": self.code,
            "sample_type": _SAMPLE_TYPES.get(kind, kind),
            "organism": f"NCBITaxon:{source['organismTaxid']}" if source["organismTaxid"] else None,
        }
        if sample["sample_type"] != source["sampleType"]:
            self.property(sample, "Dataset", "sampleType", source["sampleType"])
        self.properties(sample, "Dataset", source)
        for name, slot, prefixes in _SAMPLE_TERMS:
            term = _text(source[name])
            if term and term.startswith("CVCL_"):
                term = term.replace("_", ":", 1)
            if term and term.partition(":")[0] in prefixes:
                sample[slot] = term
            else:
                self.property(sample, "Dataset", name, source[name])
        self.tables["samples"].append(sample)
        self.tables["study_sample_associations"].append(
            {"study_id": self.study_id, "sample_id": self.sample_id})
        protocol = [
            f"{heading}: {source[name].strip()}"
            for name, heading in (("samplePreparation", "Sample preparation"),
                                  ("gridPreparation", "Grid preparation"), ("otherSetup", "Other setup"))
            if _text(source[name])
        ]
        if protocol:
            self.tables["sample_preparations"].append({
                "id": f"{self.sample_id}/preparation",
                "preparation_type": "cryo_em",
                "sample_id": self.sample_id,
                "protocol_description": "\n\n".join(protocol),
            })

    def experiment(self) -> None:
        series = self.rows("Tiltseries")

        def shared(name: str) -> Any:
            """A value for the whole run, only where its tilt series agree on it."""
            values = {row[name] for row in series}
            return values.pop() if len(values) == 1 else None

        voltage = shared("accelerationVoltage")
        experiment: dict[str, Any] = {
            "id": self.experiment_id,
            "title": f"{self.code} run {self.run['name']}",
            "experiment_code": f"{self.code}-{self.run['name']}",
            "technique": "cryo_et",
            "raw_data_location": self.run["s3Prefix"],
            "accelerating_voltage": _quantity(voltage / 1000, "kV") if voltage else None,
            "cs": _quantity(shared("sphericalAberrationConstant"), "mm"),
            "acquisition_software": _text(shared("dataAcquisitionSoftware")),
        }
        self.properties(experiment, "Run", self.run)
        for row in self.rows("IdentifiedObject"):
            identifier = f" ({row['objectId']})" if _text(row["objectId"]) else ""
            details = [t for t in (_text(row["objectState"]), _text(row["objectDescription"])) if t]
            self.property(experiment, "IdentifiedObject", "objectName",
                          "; ".join([f"{row['objectName']}{identifier}", *details]))
        self.tables["experiment_runs"].append(experiment)
        self.tables["study_experiment_associations"].append(
            {"study_id": self.study_id, "experiment_id": self.experiment_id})
        self.tables["experiment_sample_associations"].append(
            {"experiment_id": self.experiment_id, "sample_id": self.sample_id})
        for row in series:
            self.instrument(row)

    def instrument(self, row: dict) -> None:
        model, camera = _text(row["microscopeModel"]), _text(row["cameraModel"])
        maker, camera_maker = _text(row["microscopeManufacturer"]), _text(row["cameraManufacturer"])
        energy_filter, phase_plate = row["microscopeEnergyFilter"], row["microscopePhasePlate"]

        def present(text: str | None) -> bool | None:
            return True if _text(text) else False if (text or "").strip().lower() == "none" else None

        voltage = row["accelerationVoltage"]
        instrument: dict[str, Any] = {
            "instrument_type": "CryoEMInstrument",
            "title": " with ".join(t for t in (model, camera) if t) or None,
            "manufacturer": _MAKERS.get(maker, maker),
            "model": model,
            "accelerating_voltage": _quantity(voltage / 1000, "kV") if voltage else None,
            "cs": _quantity(row["sphericalAberrationConstant"], "mm"),
            "detector_manufacturer": _MAKERS.get(camera_maker, camera_maker),
            "detector_model": camera,
            "energy_filter_present": present(energy_filter),
            "energy_filter_model": _text(energy_filter),
            "phase_plate": present(phase_plate),
            "phase_plate_type": _text(phase_plate),
        }
        self.property(instrument, "Tiltseries", "microscopeAdditionalInfo", row["microscopeAdditionalInfo"])
        # The portal has no microscope record, so one set of values within a portal dataset is one row.
        # That includes the free-text additional information: different text makes another row.
        digest = hashlib.sha256(json.dumps(instrument, sort_keys=True).encode()).hexdigest()[:8]
        instrument["id"] = f"{self.study_id}/instrument/{digest}"
        instrument["instrument_code"] = f"{self.code}-{digest}"
        if self.add_once("instruments", instrument):
            self.tables["experiment_instrument_associations"].append(
                {"experiment_id": self.experiment_id, "instrument_id": instrument["id"]})

    # ---- images ----------------------------------------------------------------------------

    def series_id(self, number: int) -> str:
        return f"{self.base}/tilt_series/{number}"

    def tilt_series(self) -> None:
        for row in self.rows("GainFile"):
            self.file(self.run_id, f"gain-{row['id']}", row["s3FilePath"], "gain_reference")
        for row in self.rows("FrameAcquisitionFile"):
            self.file(self.run_id, f"mdoc-{row['id']}", row["s3MdocPath"], "metadata")
        for row in self.rows("Frame"):
            corrected = row["isGainCorrected"]
            self.frame_files[row["id"]] = self.file(
                f"{self.base}/frame/{row['id']}", "movie", row["s3FramePath"], "movie", row["fileSize"],
                description=None if corrected is None
                else f"Movie of one tilt; {'already' if corrected else 'not'} gain corrected",
            )
        used: set[int] = set()
        for row in self.rows("Tiltseries"):
            used |= self.one_tilt_series(row)
        series = self.rows("Tiltseries")
        for frame in self.rows("Frame"):
            if frame["id"] in used:
                continue
            self.left_out["Recorded movies matched to no image in a tilt-series stack, kept as Movie rows"] += 1
            self.tables["images"].append({
                "id": f"{self.base}/frame/{frame['id']}",
                "image_type": "Movie",
                "title": f"{self.run['name']} movie {frame['acquisitionOrder']}",
                "description": "Recorded for this run but matched to no image in a tilt-series stack",
                "file_name": PurePosixPath(frame["s3FramePath"] or f"frame-{frame['id']}").name,
                "tilt_series_id": self.series_id(series[0]["id"]) if len(series) == 1 else None,
                **self.exposure(frame),
            })

    @staticmethod
    def exposure(frame: dict) -> dict:
        # The portal's accumulatedDose is the dose before the frame, as accumulated_dose is here: it
        # is 0 for the first frame. Its schema's wording (total accumulated dose) leaves that open.
        unit = "electrons per Angstrom squared"
        return {
            "acquisition_order": frame["acquisitionOrder"],
            "accumulated_dose": _quantity(frame["accumulatedDose"], unit),
            "dose": _quantity(frame["exposureDose"], unit),
        }

    def one_tilt_series(self, row: dict) -> set[int]:
        """Add a tilt series and its images; returns the ids of the frames its images came from."""
        series_id = self.series_id(row["id"])
        mrc = self.file(series_id, "mrc", row["s3MrcFile"], "tilt_series", row["fileSizeMrc"])
        zarr = self.file(series_id, "ome_zarr", row["s3OmezarrDir"], "tilt_series", row["fileSizeOmezarr"])
        self.file(series_id, "angles", row["s3AngleList"], "metadata")
        degrees = "degrees"
        series: dict[str, Any] = {
            "id": series_id,
            "title": f"Tilt series {self.run['name']}",
            "experiment_id": self.experiment_id,
            "run_name": self.run["name"],
            "acquisition": {
                "tilting_scheme": tilting_scheme(row["tiltingScheme"]),
                "tilt_angle_min": _quantity(row["tiltMin"], degrees),
                "tilt_angle_max": _quantity(row["tiltMax"], degrees),
                "tilt_angle_increment": _quantity(row["tiltStep"], degrees),
                "tilt_axis_angle": _quantity(row["tiltAxis"], degrees),
                "total_dose": _quantity(row["totalFlux"], "electrons per Angstrom squared"),
            },
            "file_id": mrc or zarr,
            "pixel_size": _quantity(row["pixelSpacing"], "Angstroms"),
            "dimensions_x": _quantity(row["sizeX"], "pixels"),
            "dimensions_y": _quantity(row["sizeY"], "pixels"),
            "dimensions_z": _quantity(row["sizeZ"], "images"),
            "binning_from_frames": row["binningFromFrames"],
            "aligned_tilt_series_binning": row["alignedTiltseriesBinning"],
            "is_aligned": row["isAligned"],
            "tilt_series_quality": row["tiltSeriesQuality"],
            "microscope_image_corrector": _text(row["microscopeImageCorrector"]),
            "related_empiar_entry": _text(row["relatedEmpiarEntry"]),
        }
        self.property(series, "Tiltseries", "tiltingScheme", row["tiltingScheme"])
        if _text(row["tiltingScheme"]) and not series["acquisition"]["tilting_scheme"]:
            self.warnings.append(
                f"Tilt scheme {row['tiltingScheme']!r} has no enum value; kept in additional_properties.")
        self.properties(series, "Tiltseries", {**row, "microscopeAdditionalInfo": None})
        self.tables["tilt_series"].append(series)

        frames = {frame["id"]: frame for frame in self.rows("Frame")}
        used: set[int] = set()
        # file_name is required, so with no file the images get the run's name, which has no extension.
        stack = PurePosixPath(row["s3MrcFile"] or row["s3OmezarrDir"] or self.run["name"]).name
        if not (mrc or zarr):
            self.warnings.append(f"Tilt series {row['id']} has no file; its images give the run's name as file_name.")
        for section in sorted(self.rows("PerSectionParameters", tiltseriesId=row["id"]),
                              key=lambda s: s["zIndex"]):
            frame = frames.get(section["frameId"])
            phase, limit = section["phaseShift"], section["maxResolution"]
            if phase == 0 and not _text(row["microscopePhasePlate"]):
                phase = None
                self.left_out["Phase shifts of 0 left out, since no phase plate is named"] += 1
            if limit == 0:
                limit = None
                self.left_out["Resolution limits of 0 left out as not estimated"] += 1
            self.tables["images"].append({
                "id": f"{series_id}/image/{section['zIndex']}",
                "image_type": "Micrograph",
                "title": f"{self.run['name']} tilt image {section['zIndex']}",
                "file_name": stack,
                "pixel_size": _quantity(row["pixelSpacing"], "Angstroms"),
                "tilt_series_id": series_id,
                "tilt_index": section["zIndex"],
                "tilt_angle": _quantity(section["rawAngle"], degrees),
                "defocus_u": _quantity(section["majorDefocus"], "Angstroms"),
                "defocus_v": _quantity(section["minorDefocus"], "Angstroms"),
                "astigmatism_angle": _quantity(section["astigmaticAngle"], degrees),
                "phase_shift": _quantity(phase, "radians"),
                "resolution_fit_limit": _quantity(limit, "Angstroms"),
                **({"origin_movie_id": self.frame_files[frame["id"]], **self.exposure(frame)} if frame else {}),
            })
            if frame:
                used.add(frame["id"])
        return used

    def alignments(self) -> None:
        rows = self.rows("Alignment")
        series = self.rows("Tiltseries")
        known = {self.series_id(row["id"]) for row in series}
        fallback = (f"{self.run_id}/tilt_series" if not series
                    else self.series_id(series[0]["id"]) if len(series) == 1 else None)
        for row in rows:
            number = row["tiltseriesId"]
            series_id = self.series_id(number) if number else fallback
            if series_id is None:
                self.warnings.append(f"Alignment {row['id']} left out: it does not say which tilt series it aligns.")
                continue
            if series and not number:
                self.warnings.append(
                    f"Alignment {row['id']} names no tilt series; the run's only one is used.")
            if series_id not in known:
                known.add(series_id)
                self.tables["tilt_series"].append({
                    "id": series_id,
                    "title": f"Tilt series {self.run['name']}",
                    "description": "The portal has an alignment of this tilt series but no record of it in this run",
                    "experiment_id": self.experiment_id,
                    "run_name": self.run["name"],
                })
                missing = f"tilt series {number} record, which alignment {row['id']} names" if number else "tilt series record"
                self.warnings.append(f"The run has no {missing}; an otherwise empty one stands in for it.")
            alignment_id = f"{self.base}/alignment/{row['id']}"
            self.series_of[row["id"]] = series_id
            sidecar = self.file(alignment_id, "metadata", row["s3AlignmentMetadata"], "tilt_series_alignment")
            alignment: dict[str, Any] = {
                "id": alignment_id,
                "title": f"{self.run['name']} alignment {row['id']}",
                "tilt_series_id": series_id,
                "alignment_type": f"{row['alignmentType'].lower()}_alignment" if row["alignmentType"] else None,
                "alignment_method": row["alignmentMethod"],
                "file_ids": [sidecar] if sidecar else None,
                "x_rotation_offset": _quantity(row["xRotationOffset"], "degrees"),
                "tilt_offset": _quantity(row["tiltOffset"], "degrees"),
            }
            for axis in "xyz":
                alignment[f"volume_dimension_{axis}"] = _quantity(row[f"volume{axis.upper()}Dimension"], "Angstroms")
                alignment[f"volume_offset_{axis}"] = _quantity(row[f"volume{axis.upper()}Offset"], "Angstroms")
            if text := row["affineTransformationMatrix"]:
                alignment["affine_transformation_matrix"] = _matrix(_nested(text), 4)
            self.properties(alignment, "Alignment", row)
            self.tables["tilt_series_alignments"].append(alignment)
            for section in sorted(self.rows("PerSectionAlignmentParameters", alignmentId=row["id"]),
                                  key=lambda s: s["zIndex"]):
                rotation = section["inPlaneRotation"]
                self.tables["tilt_series_alignment_parameters"].append({
                    "alignment_id": alignment_id,
                    "tilt_index": section["zIndex"],
                    "x_offset": _quantity(section["xOffset"], "Angstroms"),
                    "y_offset": _quantity(section["yOffset"], "Angstroms"),
                    "in_plane_rotation": _matrix(rotation, 2) if rotation else None,
                    "volume_x_rotation": _quantity(section["volumeXRotation"], "degrees"),
                    "alignment_tilt_angle": _quantity(section["tiltAngle"], "degrees"),
                })

    def tomograms(self) -> None:
        for row in self.rows("Tomogram"):
            tomogram_id = f"{self.base}/tomogram/{row['id']}"
            self.file(tomogram_id, "mrc", row["s3MrcFile"], "tomogram", row["fileSizeMrc"])
            self.file(tomogram_id, "ome_zarr", row["s3OmezarrDir"], "tomogram", row["fileSizeOmezarr"])
            aligned = row["alignmentId"] in self.series_of
            tomogram: dict[str, Any] = {
                "id": tomogram_id,
                "image_type": "Tomogram",
                "title": f"{row['name'] or self.run['name']} tomogram, "
                         f"{row['processing'] or 'processing not stated'}, {row['voxelSpacing']} Angstrom voxels",
                "file_name": PurePosixPath(row["s3MrcFile"] or row["s3OmezarrDir"] or f"tomogram-{row['id']}").name,
                "tilt_series_id": self.series_of.get(row["alignmentId"]),
                "alignment_id": f"{self.base}/alignment/{row['alignmentId']}" if aligned else None,
                "voxel_size": _quantity(row["voxelSpacing"], "Angstroms"),
                "fiducial_alignment_status": (row["fiducialAlignmentStatus"] or "").lower() or None,
                "reconstruction_method": (row["reconstructionMethod"] or "").lower().replace(" ", "_") or None,
                "reconstruction_software": _text(row["reconstructionSoftware"]),
                "processing": row["processing"],
                "processing_software": _text(row["processingSoftware"]),
                "ctf_corrected": row["ctfCorrected"],
                "is_author_submitted": row["isAuthorSubmitted"],
            }
            for axis in "xyz":
                tomogram[f"dimensions_{axis}"] = _quantity(row[f"size{axis.upper()}"], "voxels")
                tomogram[f"offset_{axis}"] = _quantity(row[f"offset{axis.upper()}"], "voxels")
            self.properties(tomogram, "Tomogram", row)
            authors = sorted(self.rows("TomogramAuthor", tomogramId=row["id"]),
                             key=lambda a: (a["authorListOrder"] is None, a["authorListOrder"]))
            self.property(tomogram, "TomogramAuthor", "name", "; ".join(a["name"].strip() for a in authors))
            self.tables["images"].append(tomogram)

    # ---- annotations -------------------------------------------------------------------------

    def annotations(self) -> None:
        for row in self.rows("Annotation"):
            annotation_id = f"{self.base}/annotation/{row['id']}"
            shapes = self.rows("AnnotationShape", annotationId=row["id"])
            has_points = any("Point" in shape["shapeType"] for shape in shapes)
            count = row["objectCount"]
            if count == 0 and not has_points:
                count = None
                self.left_out["Object counts of 0 left out, on annotations with no points"] += 1
            annotation: dict[str, Any] = {
                "id": annotation_id,
                "title": f"{self.run['name']} {row['objectName']}",
                "annotated_object": object_curie(row["objectId"]),
                "object_name": row["objectName"],
                "object_description": _text(row["objectDescription"]),
                "object_state": _text(row["objectState"]),
                "object_count": count,
                "method_type": row["methodType"],
                "method_description": _text(row["annotationMethod"]),
                "software_name": _text(row["annotationSoftware"]),
                "ground_truth_status": row["groundTruthStatus"],
                "confidence_precision": _quantity(row["confidencePrecision"], "percent"),
                "confidence_recall": _quantity(row["confidenceRecall"], "percent"),
                "ground_truth_used": _text(row["groundTruthUsed"]),
            }
            links = [link for link in self.rows("AnnotationMethodLink", annotationId=row["id"]) if _text(link["link"])]
            if links:
                annotation["method_links"] = [
                    {"link_url": link["link"], "link_type": link["linkType"], "link_name": _text(link["name"])}
                    for link in links
                ]
            # Kept where our spelling differs, and where the identifier is of no known kind (None here).
            if annotation["annotated_object"] != row["objectId"]:
                self.property(annotation, "Annotation", "objectId", row["objectId"])
            self.properties(annotation, "Annotation", row)
            self.tables["spatial_annotations"].append(annotation)
            self.file(annotation_id, "metadata", row["s3MetadataPath"], "metadata")
            self.authors("spatial_annotation_person_associations", "annotation_id", annotation_id,
                         self.rows("AnnotationAuthor", annotationId=row["id"]))
            sources: list[str] = []
            for shape in shapes:
                sources.extend(self.shape(annotation_id, shape))
            for source in dict.fromkeys(sources):
                self.property(annotation, "AnnotationFile", "source", source)

    def shape(self, annotation_id: str, shape: dict) -> list[str]:
        """Add one shape and its files; returns who the portal says each file came from."""
        shape_id = f"{self.base}/annotation_shape/{shape['id']}"
        kind = re.sub(r"(?<!^)([A-Z])", r"_\1", shape["shapeType"]).lower()
        self.tables["annotation_shapes"].append(
            {"id": shape_id, "annotation_id": annotation_id, "shape_type": kind})
        data_type = ("particle_coordinates" if kind in ("point", "oriented_point", "instance_segmentation")
                     else "mesh" if kind == "mesh" else "segmentation" if "mask" in kind else "metadata")
        sources = []
        for row in self.rows("AnnotationFile", annotationShapeId=shape["id"]):
            file_format = _EXTENSIONS.get(row["format"], row["format"])
            file_id = self.file(shape_id, str(row["id"]), row["s3Path"], data_type, row["fileSize"],
                                file_format=file_format if file_format in _FILE_FORMATS else None)
            if file_id is None:
                continue
            if row["source"]:
                sources.append(row["source"])
            self.tables["annotation_shape_file_associations"].append({"shape_id": shape_id, "file_id": file_id})
            self.place(file_id, row)
        return sources

    def place(self, file_id: str, row: dict) -> None:
        """
        Say whose coordinates an annotation file uses.

        The portal names an alignment and a voxel spacing record, not a tomogram. A tomogram fits
        when it has both; comparing the spacing alone would also match tomograms from another
        alignment, whose voxels are somewhere else.
        """
        alignment, spacing_id = row["alignmentId"], row["tomogramVoxelSpacingId"]
        spacing = next((s["voxelSpacing"] for s in self.rows("TomogramVoxelSpacing", id=spacing_id)), None)
        if alignment not in self.series_of or spacing is None:
            what = "voxel spacing" if alignment in self.series_of else "alignment"
            self.left_out[f"Annotation files not placed, since their {what} is not given or was not loaded"] += 1
            return
        link = {
            "file_id": file_id,
            "alignment_id": f"{self.base}/alignment/{alignment}",
            "voxel_spacing": _quantity(spacing, "Angstroms"),
        }
        fitting = self.rows("Tomogram", alignmentId=alignment, tomogramVoxelSpacingId=spacing_id)
        self.tables["annotation_file_reconstruction_associations"].extend(
            [{**link, "tomogram_id": f"{self.base}/tomogram/{t['id']}"} for t in fitting] or [link])
