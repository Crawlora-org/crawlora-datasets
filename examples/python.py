import os

from crawlora_datasets import DatasetsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DatasetsClient(api_key=api_key) as client:
    list = client.list()
    print('list', list)
    airbnb_hosts_search = client.airbnb_hosts_search(location='New York', page_size=3)
    print('airbnb_hosts_search', airbnb_hosts_search)
