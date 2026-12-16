"""
ETL loaders for importing data from external structural biology repositories.

Available loaders:
- SASBDBLoader: Small Angle Scattering Biological Data Bank
- SimpleScatteringLoader: Simple Scattering (SEC-SAXS from SIBYLS)
- EMSLLoader: EMSL public API transactions and metadata
- SSRLMXLoader: SSRL macromolecular crystallography (DCSS snapshots + sidecars)
- ANLLambdaLoader: ANL LAMBDA API (SBC MX experiments and the LIMS export; needs an API key)
- MDRepoLoader: Public molecular dynamics simulation metadata
- CryoETPortalLoader: Biohub CryoET Data Portal runs (tilt series, tomograms, annotations)

Example:
    >>> from lambda_ber_schema.loaders import SASBDBLoader
    >>> loader = SASBDBLoader()
    >>> result = loader.load("SASDA52")
    >>> result.dataset.id
    'sasbdb:SASDA52'
"""

from lambda_ber_schema.loaders.anl_lambda import ANLLambdaLoader
from lambda_ber_schema.loaders.base import BaseLoader, LoaderResult
from lambda_ber_schema.loaders.batch import BatchLoader, BatchProgress
from lambda_ber_schema.loaders.cache import ResponseCache
from lambda_ber_schema.loaders.cryoet_portal import CryoETPortalLoader
from lambda_ber_schema.loaders.emsl import EMSLLoader
from lambda_ber_schema.loaders.mdrepo import MDRepoLoader
from lambda_ber_schema.loaders.pdb import PDBLoader
from lambda_ber_schema.loaders.sasbdb import SASBDBLoader
from lambda_ber_schema.loaders.simplescattering import SimpleScatteringLoader
from lambda_ber_schema.loaders.ssrl_mx import SSRLMXLoader

__all__ = [
    "ANLLambdaLoader",
    "BaseLoader",
    "BatchLoader",
    "BatchProgress",
    "CryoETPortalLoader",
    "EMSLLoader",
    "LoaderResult",
    "MDRepoLoader",
    "PDBLoader",
    "ResponseCache",
    "SASBDBLoader",
    "SimpleScatteringLoader",
    "SSRLMXLoader",
]
