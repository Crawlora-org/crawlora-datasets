"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class DatasetsClient(CrawloraClient):
    """Synchronous Datasets API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-datasets-python/0.1.0')
        super().__init__(*args, **kwargs)

    def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_hosts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-hosts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_hosts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-hosts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_hosts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-hosts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_markets_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-markets-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_markets_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-markets-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_markets_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-markets-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def airbnb_markets_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-airbnb-markets-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def antibot_domains_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-antibot-domains-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def antibot_domains_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-antibot-domains-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def antibot_domains_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-antibot-domains-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def antibot_domains_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-antibot-domains-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_books_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-books-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_books_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-books-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_books_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-books-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_maps_places_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-maps-places-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_maps_places_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-maps-places-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_maps_places_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-maps-places-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_maps_places_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-maps-places-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_podcasts_shows_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-podcasts-shows-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_podcasts_shows_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-podcasts-shows-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_podcasts_shows_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apple-podcasts-shows-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_charts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-charts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_charts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-charts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_charts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-charts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_reviews_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-reviews-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_reviews_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-reviews-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def apps_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-apps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_scamtracker_reports_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-scamtracker-reports-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_scamtracker_reports_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-scamtracker-reports-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def bbb_scamtracker_reports_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-bbb-scamtracker-reports-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def boxofficemojo_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-boxofficemojo-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def boxofficemojo_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-boxofficemojo-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def boxofficemojo_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-boxofficemojo-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def chrome_extensions_trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-chrome-extensions-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_filings_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-filings-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_filings_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-filings-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_filings_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-filings-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_filings_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-filings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_transactions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-transactions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_transactions_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-transactions-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_transactions_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-transactions-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    def congress_transactions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-congress-transactions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def creators_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-creators-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def creators_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-creators-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def creators_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-creators-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_organizations_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-organizations-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_organizations_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-organizations-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_organizations_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-organizations-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_people_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-people-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_people_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-people-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def crunchbase_people_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-crunchbase-people-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def deadweb_domains_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-deadweb-domains-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def deadweb_domains_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-deadweb-domains-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def deadweb_domains_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-deadweb-domains-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def deadweb_domains_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-deadweb-domains-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def doordash_stores_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-doordash-stores-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def doordash_stores_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-doordash-stores-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def doordash_stores_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-doordash-stores-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def doordash_stores_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-doordash-stores-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def facebook_pages_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-facebook-pages-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def facebook_pages_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-facebook-pages-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def facebook_pages_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-facebook-pages-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_accounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-accounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_accounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-accounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_accounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-accounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_groups_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-groups-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_groups_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-groups-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def gab_groups_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-gab-groups-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def github_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-github-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def github_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-github-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def github_users_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-github-users-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def github_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-github-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_authors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-authors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_authors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-authors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_authors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-authors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_books_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-books-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_books_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-books-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def goodreads_books_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-goodreads-books-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_map_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-google-map-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_map_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-google-map-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_map_businesses_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-google-map-businesses-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_map_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-google-map-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def housing_markets_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-housing-markets-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def housing_markets_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-housing-markets-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def housing_markets_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-housing-markets-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def instagram_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-instagram-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def instagram_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-instagram-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def instagram_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-instagram-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_companies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-companies', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_company_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-company-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def journalists_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-journalists-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def journalists_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-journalists-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def journalists_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-journalists-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_products_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-products-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_showcases_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-showcases-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_showcases_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-showcases-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def linkedin_showcases_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-linkedin-showcases-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def llms_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-llms-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def llms_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-llms-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def llms_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-llms-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def microsoft_store_apps_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-microsoft-store-apps-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def microsoft_store_apps_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-microsoft-store-apps-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def microsoft_store_apps_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-microsoft-store-apps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def numbeo_cities_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-numbeo-cities-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def numbeo_cities_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-numbeo-cities-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def numbeo_cities_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-numbeo-cities-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def numbeo_countries_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-numbeo-countries-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def numbeo_countries_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-numbeo-countries-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_advisors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-advisors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_advisors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-advisors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_advisors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-advisors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_funds_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-funds-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_funds_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-funds-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_funds_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-funds-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_investors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-investors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_investors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-investors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_investors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-investors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_limited_partners_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-limited-partners-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_limited_partners_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-limited-partners-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def pitchbook_limited_partners_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-pitchbook-limited-partners-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def playstation_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-playstation-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def playstation_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-playstation-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def playstation_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-playstation-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_makers_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-makers-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_makers_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-makers-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_makers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-makers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_products_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-products-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_trends_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-trends-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def producthunt_trends_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-producthunt-trends-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def reddit_trending_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-reddit-trending-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def reddit_trending_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-reddit-trending-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def reddit_trending_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-reddit-trending-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_companies_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-companies-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_companies_insider(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-companies-insider', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_institutional_positions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-institutional-positions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def sec_institutional_positions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-sec-institutional-positions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def starbucks_stores_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-starbucks-stores-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def starbucks_stores_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-starbucks-stores-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def starbucks_stores_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-starbucks-stores-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def starbucks_stores_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-starbucks-stores-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_achievements_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-achievements-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_achievements_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-achievements-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_achievements_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-achievements-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_charts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-charts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_charts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-charts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_charts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-charts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_news_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-news-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_news_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-news-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_news_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-news-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_playercounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-playercounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_playercounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-playercounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_playercounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-playercounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_prices_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-prices-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_prices_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-prices-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_prices_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-prices-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_reviews_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-reviews-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_reviews_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-reviews-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def steam_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-steam-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def substack_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-substack-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def substack_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-substack-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def substack_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-substack-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def techstack_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-techstack-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def techstack_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-techstack-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def techstack_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-techstack-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def threads_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-threads-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def threads_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-threads-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def threads_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-threads-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustmrr_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustmrr-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustmrr_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustmrr-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustmrr_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustmrr-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustmrr_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustmrr-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustpilot_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustpilot-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustpilot_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustpilot-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def trustpilot_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-trustpilot-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def truthsocial_accounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-truthsocial-accounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def truthsocial_accounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-truthsocial-accounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def truthsocial_accounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-truthsocial-accounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def twitch_streamers_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-twitch-streamers-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def twitch_streamers_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-twitch-streamers-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def twitch_streamers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-twitch-streamers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def vehicle_listings_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-vehicle-listings-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def vehicle_listings_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-vehicle-listings-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def vehicle_listings_price_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-vehicle-listings-price-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def vehicle_listings_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-vehicle-listings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def x_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-x-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def x_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-x-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def x_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-x-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def xbox_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-xbox-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def xbox_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-xbox-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def xbox_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-xbox-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def youtube_creators_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-youtube-creators-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def youtube_creators_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-youtube-creators-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def youtube_creators_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('datasets-youtube-creators-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncDatasetsClient(AsyncCrawloraClient):
    """Asynchronous Datasets API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-datasets-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_hosts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-hosts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_hosts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-hosts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_hosts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-hosts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_markets_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-markets-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_markets_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-markets-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_markets_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-markets-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airbnb_markets_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-airbnb-markets-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def antibot_domains_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-antibot-domains-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def antibot_domains_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-antibot-domains-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def antibot_domains_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-antibot-domains-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def antibot_domains_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-antibot-domains-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_books_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-books-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_books_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-books-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_books_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-books-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_maps_places_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-maps-places-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_maps_places_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-maps-places-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_maps_places_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-maps-places-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_maps_places_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-maps-places-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_podcasts_shows_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-podcasts-shows-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_podcasts_shows_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-podcasts-shows-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_podcasts_shows_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apple-podcasts-shows-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_charts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-charts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_charts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-charts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_charts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-charts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_reviews_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-reviews-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_reviews_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-reviews-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apps_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-apps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_scamtracker_reports_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-scamtracker-reports-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_scamtracker_reports_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-scamtracker-reports-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bbb_scamtracker_reports_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-bbb-scamtracker-reports-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def boxofficemojo_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-boxofficemojo-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def boxofficemojo_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-boxofficemojo-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def boxofficemojo_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-boxofficemojo-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chrome_extensions_trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-chrome-extensions-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_filings_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-filings-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_filings_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-filings-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_filings_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-filings-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_filings_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-filings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_transactions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-transactions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_transactions_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-transactions-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_transactions_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-transactions-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def congress_transactions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-congress-transactions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def creators_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-creators-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def creators_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-creators-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def creators_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-creators-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_organizations_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-organizations-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_organizations_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-organizations-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_organizations_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-organizations-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_people_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-people-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_people_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-people-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crunchbase_people_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-crunchbase-people-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deadweb_domains_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-deadweb-domains-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deadweb_domains_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-deadweb-domains-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deadweb_domains_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-deadweb-domains-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deadweb_domains_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-deadweb-domains-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def doordash_stores_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-doordash-stores-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def doordash_stores_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-doordash-stores-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def doordash_stores_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-doordash-stores-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def doordash_stores_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-doordash-stores-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facebook_pages_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-facebook-pages-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facebook_pages_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-facebook-pages-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def facebook_pages_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-facebook-pages-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_accounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-accounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_accounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-accounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_accounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-accounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_groups_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-groups-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_groups_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-groups-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gab_groups_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-gab-groups-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def github_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-github-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def github_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-github-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def github_users_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-github-users-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def github_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-github-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_authors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-authors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_authors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-authors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_authors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-authors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_books_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-books-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_books_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-books-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def goodreads_books_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-goodreads-books-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_map_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-google-map-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_map_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-google-map-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_map_businesses_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-google-map-businesses-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_map_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-google-map-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def housing_markets_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-housing-markets-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def housing_markets_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-housing-markets-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def housing_markets_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-housing-markets-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instagram_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-instagram-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instagram_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-instagram-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instagram_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-instagram-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_companies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-companies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_company_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-company-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def journalists_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-journalists-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def journalists_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-journalists-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def journalists_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-journalists-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_products_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-products-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_showcases_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-showcases-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_showcases_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-showcases-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def linkedin_showcases_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-linkedin-showcases-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def llms_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-llms-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def llms_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-llms-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def llms_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-llms-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def microsoft_store_apps_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-microsoft-store-apps-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def microsoft_store_apps_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-microsoft-store-apps-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def microsoft_store_apps_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-microsoft-store-apps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def numbeo_cities_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-numbeo-cities-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def numbeo_cities_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-numbeo-cities-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def numbeo_cities_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-numbeo-cities-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def numbeo_countries_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-numbeo-countries-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def numbeo_countries_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-numbeo-countries-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_advisors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-advisors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_advisors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-advisors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_advisors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-advisors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_funds_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-funds-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_funds_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-funds-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_funds_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-funds-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_investors_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-investors-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_investors_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-investors-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_investors_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-investors-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_limited_partners_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-limited-partners-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_limited_partners_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-limited-partners-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pitchbook_limited_partners_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-pitchbook-limited-partners-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playstation_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-playstation-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playstation_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-playstation-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playstation_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-playstation-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_makers_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-makers-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_makers_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-makers-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_makers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-makers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_products_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-products-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_trends_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-trends-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def producthunt_trends_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-producthunt-trends-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reddit_trending_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-reddit-trending-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reddit_trending_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-reddit-trending-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reddit_trending_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-reddit-trending-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_companies_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-companies-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_companies_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-companies-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_companies_insider(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-companies-insider', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_companies_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-companies-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_institutional_positions_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-institutional-positions-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sec_institutional_positions_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-sec-institutional-positions-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def starbucks_stores_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-starbucks-stores-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def starbucks_stores_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-starbucks-stores-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def starbucks_stores_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-starbucks-stores-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def starbucks_stores_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-starbucks-stores-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_achievements_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-achievements-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_achievements_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-achievements-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_achievements_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-achievements-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_charts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-charts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_charts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-charts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_charts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-charts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_news_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-news-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_news_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-news-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_news_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-news-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_playercounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-playercounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_playercounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-playercounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_playercounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-playercounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_prices_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-prices-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_prices_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-prices-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_prices_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-prices-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_reviews_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-reviews-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_reviews_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-reviews-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def steam_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-steam-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def substack_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-substack-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def substack_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-substack-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def substack_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-substack-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def techstack_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-techstack-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def techstack_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-techstack-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def techstack_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-techstack-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def threads_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-threads-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def threads_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-threads-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def threads_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-threads-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustmrr_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustmrr-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustmrr_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustmrr-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustmrr_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustmrr-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustmrr_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustmrr-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustpilot_businesses_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustpilot-businesses-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustpilot_businesses_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustpilot-businesses-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trustpilot_businesses_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-trustpilot-businesses-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def truthsocial_accounts_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-truthsocial-accounts-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def truthsocial_accounts_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-truthsocial-accounts-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def truthsocial_accounts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-truthsocial-accounts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def twitch_streamers_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-twitch-streamers-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def twitch_streamers_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-twitch-streamers-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def twitch_streamers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-twitch-streamers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vehicle_listings_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-vehicle-listings-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vehicle_listings_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-vehicle-listings-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vehicle_listings_price_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-vehicle-listings-price-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vehicle_listings_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-vehicle-listings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def x_users_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-x-users-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def x_users_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-x-users-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def x_users_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-x-users-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def xbox_games_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-xbox-games-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def xbox_games_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-xbox-games-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def xbox_games_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-xbox-games-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def youtube_creators_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-youtube-creators-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def youtube_creators_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-youtube-creators-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def youtube_creators_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('datasets-youtube-creators-search', params, response_type=response_type, timeout=timeout, headers=headers)
