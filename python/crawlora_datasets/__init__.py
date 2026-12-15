"""Typed Datasets client for the Crawlora hosted API."""

from .platform import DatasetsClient, AsyncDatasetsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DatasetsClient
AsyncClient = AsyncDatasetsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Datasets'
PLATFORM = 'datasets'
CONTRACT_REVISION = 'sha256:d62b0ff32dc98c3d09db1f6ea2ec84b807dfde237dadb01174bb50daedeea3c4'

__all__ = [
    "DatasetsClient", "AsyncDatasetsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]

from .workflows import dataset_pages as dataset_pages, dataset_rows as dataset_rows, dataset_jsonl as dataset_jsonl, dataset_csv as dataset_csv, dataset_dataframe as dataset_dataframe
__all__ += ['dataset_pages', 'dataset_rows', 'dataset_jsonl', 'dataset_csv', 'dataset_dataframe']
