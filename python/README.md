# crawlora-datasets — Datasets API client for Python

Python client for Crawlora's hosted Datasets API. It exposes 226 API endpoints covering dataset catalogues, record search and lookup, facets, and dataset-specific summaries. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-homepage). A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. 

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-pricing)

## Install

```sh
python -m pip install crawlora-datasets
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_datasets import DatasetsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DatasetsClient(api_key=api_key) as client:
    result_1 = client.list()
    print(result_1)
    result_2 = client.airbnb_hosts_search(location='New York', page_size=3)
    print(result_2)
```

The package also exports `Client` as an alias for `DatasetsClient`. Operation
methods are available directly in snake_case and through the `datasets`
group. The async package client is `AsyncDatasetsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-datasets/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-datasets/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_datasets import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.list()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-datasets/blob/main/examples/python.py) for a complete usage example.

## Supported Datasets API endpoints

This package exposes every route below through direct snake_case methods and the `datasets` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-datasets/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/datasets` | `datasets-list` | List stored scraped datasets |
| `GET` | `/datasets/airbnb-hosts/facets` | `datasets-airbnb-hosts-facets` | Facet the Airbnb hosts dataset |
| `GET` | `/datasets/airbnb-hosts/items/{id}` | `datasets-airbnb-hosts-item` | Get an Airbnb host from the dataset |
| `GET` | `/datasets/airbnb-hosts/search` | `datasets-airbnb-hosts-search` | Search the Airbnb hosts dataset |
| `GET` | `/datasets/airbnb-markets/facets` | `datasets-airbnb-markets-facets` | Facet the Airbnb markets dataset |
| `GET` | `/datasets/airbnb-markets/items/{country}` | `datasets-airbnb-markets-item` | Get an Airbnb market from the dataset |
| `GET` | `/datasets/airbnb-markets/nearby` | `datasets-airbnb-markets-nearby` | Airbnb market density near a coordinate |
| `GET` | `/datasets/airbnb-markets/search` | `datasets-airbnb-markets-search` | Search the Airbnb markets dataset |
| `GET` | `/datasets/antibot-domains/facets` | `datasets-antibot-domains-facets` | Discover Anti-bot Adoption Index values |
| `GET` | `/datasets/antibot-domains/items/{domain}` | `datasets-antibot-domains-item` | Get one domain from the Anti-bot Adoption Index |
| `GET` | `/datasets/antibot-domains/search` | `datasets-antibot-domains-search` | Search the Anti-bot Adoption Index dataset |
| `GET` | `/datasets/antibot-domains/summary` | `datasets-antibot-domains-summary` | Summarize the Anti-bot Adoption Index |
| `GET` | `/datasets/apple-books/facets` | `datasets-apple-books-facets` | Discover Apple Books dataset values |
| `GET` | `/datasets/apple-books/items/{kind}/{id}` | `datasets-apple-books-item` | Get an Apple Books record |
| `GET` | `/datasets/apple-books/search` | `datasets-apple-books-search` | Search Apple Books records |
| `GET` | `/datasets/apple-maps-places/facets` | `datasets-apple-maps-places-facets` | Facet stored Apple Maps places |
| `GET` | `/datasets/apple-maps-places/items/{place_id}` | `datasets-apple-maps-places-item` | Get a stored Apple Maps place |
| `GET` | `/datasets/apple-maps-places/nearby` | `datasets-apple-maps-places-nearby` | Find nearby stored Apple Maps places |
| `GET` | `/datasets/apple-maps-places/search` | `datasets-apple-maps-places-search` | Search stored Apple Maps places |
| `GET` | `/datasets/apple-podcasts-shows/facets` | `datasets-apple-podcasts-shows-facets` | Facet Apple Podcasts shows dataset |
| `GET` | `/datasets/apple-podcasts-shows/items/{id}` | `datasets-apple-podcasts-shows-item` | Get an Apple Podcasts show from dataset |
| `GET` | `/datasets/apple-podcasts-shows/search` | `datasets-apple-podcasts-shows-search` | Search Apple Podcasts shows dataset |
| `GET` | `/datasets/apps-charts/facets` | `datasets-apps-charts-facets` | Discover values in the app-charts dataset |
| `GET` | `/datasets/apps-charts/items/{chart_uid}` | `datasets-apps-charts-item` | Get one stored app-chart ranking |
| `GET` | `/datasets/apps-charts/search` | `datasets-apps-charts-search` | Search the app-charts dataset |
| `GET` | `/datasets/apps-reviews/facets` | `datasets-apps-reviews-facets` | Discover values in the app-reviews dataset |
| `GET` | `/datasets/apps-reviews/items/{review_uid}` | `datasets-apps-reviews-item` | Get one stored app review |
| `GET` | `/datasets/apps-reviews/search` | `datasets-apps-reviews-search` | Search the app-reviews dataset |
| `GET` | `/datasets/apps/facets` | `datasets-apps-facets` | Discover values in the apps dataset |
| `GET` | `/datasets/apps/items/{app_uid}` | `datasets-apps-item` | Get one stored app record |
| `GET` | `/datasets/apps/search` | `datasets-apps-search` | Search the apps-intelligence dataset |
| `GET` | `/datasets/bbb-businesses/facets` | `datasets-bbb-businesses-facets` | Facet the BBB businesses dataset |
| `GET` | `/datasets/bbb-businesses/items/{id}` | `datasets-bbb-businesses-item` | Get a business from the BBB businesses dataset |
| `GET` | `/datasets/bbb-businesses/search` | `datasets-bbb-businesses-search` | Search the BBB businesses dataset |
| `GET` | `/datasets/bbb-scamtracker-reports/facets` | `datasets-bbb-scamtracker-reports-facets` | Facet the BBB Scam Tracker reports dataset |
| `GET` | `/datasets/bbb-scamtracker-reports/items/{id}` | `datasets-bbb-scamtracker-reports-item` | Get a report from the BBB Scam Tracker reports dataset |
| `GET` | `/datasets/bbb-scamtracker-reports/search` | `datasets-bbb-scamtracker-reports-search` | Search the BBB Scam Tracker reports dataset |
| `GET` | `/datasets/boxofficemojo/facets` | `datasets-boxofficemojo-facets` | Facet the Box Office Mojo dataset |
| `GET` | `/datasets/boxofficemojo/items/{title_id}` | `datasets-boxofficemojo-item` | Get a Box Office Mojo title from the dataset |
| `GET` | `/datasets/boxofficemojo/search` | `datasets-boxofficemojo-search` | Search the Box Office Mojo dataset |
| `GET` | `/datasets/chrome-extensions/changes` | `datasets-chrome-extensions-changes` | Get recent Chrome Web Store item changes |
| `GET` | `/datasets/chrome-extensions/facets` | `datasets-chrome-extensions-facets` | Facet the Chrome Web Store dataset |
| `GET` | `/datasets/chrome-extensions/history/{id}` | `datasets-chrome-extensions-history` | Get Chrome Web Store item history |
| `GET` | `/datasets/chrome-extensions/items/{id}` | `datasets-chrome-extensions-item` | Get a Chrome Web Store dataset item |
| `GET` | `/datasets/chrome-extensions/metrics` | `datasets-chrome-extensions-metrics` | Get Chrome Web Store dataset metrics |
| `GET` | `/datasets/chrome-extensions/search` | `datasets-chrome-extensions-search` | Search the Chrome Web Store dataset |
| `GET` | `/datasets/chrome-extensions/trending` | `datasets-chrome-extensions-trending` | Get trending Chrome Web Store items |
| `GET` | `/datasets/congress-filings/facets` | `datasets-congress-filings-facets` | Discover Congress disclosure filings dataset values |
| `GET` | `/datasets/congress-filings/items/{id}` | `datasets-congress-filings-item` | Get one stored Congress disclosure filing |
| `GET` | `/datasets/congress-filings/metrics` | `datasets-congress-filings-metrics` | Congress disclosure filings dataset metrics |
| `GET` | `/datasets/congress-filings/search` | `datasets-congress-filings-search` | Search the Congress disclosure filings dataset |
| `GET` | `/datasets/congress-transactions/facets` | `datasets-congress-transactions-facets` | Discover Congress stock trades dataset values |
| `GET` | `/datasets/congress-transactions/items/{id}` | `datasets-congress-transactions-item` | Get one stored Congress stock trade |
| `GET` | `/datasets/congress-transactions/metrics` | `datasets-congress-transactions-metrics` | Congress stock trades dataset metrics |
| `GET` | `/datasets/congress-transactions/search` | `datasets-congress-transactions-search` | Search the Congress stock trades dataset |
| `GET` | `/datasets/creators/facets` | `datasets-creators-facets` | Discover values in the creators dataset |
| `GET` | `/datasets/creators/items/{creator_uid}` | `datasets-creators-item` | Get one stored TikTok creator |
| `GET` | `/datasets/creators/search` | `datasets-creators-search` | Search the TikTok creators dataset |
| `GET` | `/datasets/crunchbase-organizations/facets` | `datasets-crunchbase-organizations-facets` | Discover Crunchbase organizations dataset values |
| `GET` | `/datasets/crunchbase-organizations/items/{permalink}` | `datasets-crunchbase-organizations-item` | Get one stored Crunchbase organization |
| `GET` | `/datasets/crunchbase-organizations/search` | `datasets-crunchbase-organizations-search` | Search the Crunchbase organizations dataset |
| `GET` | `/datasets/crunchbase-people/facets` | `datasets-crunchbase-people-facets` | Discover Crunchbase people dataset values |
| `GET` | `/datasets/crunchbase-people/items/{permalink}` | `datasets-crunchbase-people-item` | Get one stored Crunchbase person |
| `GET` | `/datasets/crunchbase-people/search` | `datasets-crunchbase-people-search` | Search the Crunchbase people dataset |
| `GET` | `/datasets/deadweb-domains/facets` | `datasets-deadweb-domains-facets` | Discover Dead-Web Index values |
| `GET` | `/datasets/deadweb-domains/items/{domain}` | `datasets-deadweb-domains-item` | Get one domain from the Dead-Web Index |
| `GET` | `/datasets/deadweb-domains/search` | `datasets-deadweb-domains-search` | Search the Dead-Web Index dataset |
| `GET` | `/datasets/deadweb-domains/summary` | `datasets-deadweb-domains-summary` | Summarize the Dead-Web Index |
| `GET` | `/datasets/doordash-stores/facets` | `datasets-doordash-stores-facets` | Facet stored DoorDash stores |
| `GET` | `/datasets/doordash-stores/items/{store_id}` | `datasets-doordash-stores-item` | Get a stored DoorDash store |
| `GET` | `/datasets/doordash-stores/nearby` | `datasets-doordash-stores-nearby` | Find nearby stored DoorDash stores |
| `GET` | `/datasets/doordash-stores/search` | `datasets-doordash-stores-search` | Search the DoorDash store directory |
| `GET` | `/datasets/facebook-pages/facets` | `datasets-facebook-pages-facets` | Facet the Facebook Pages dataset |
| `GET` | `/datasets/facebook-pages/items/{page_id}` | `datasets-facebook-pages-item` | Get a Facebook Page from the dataset |
| `GET` | `/datasets/facebook-pages/search` | `datasets-facebook-pages-search` | Search the Facebook Pages dataset |
| `GET` | `/datasets/gab-accounts/facets` | `datasets-gab-accounts-facets` | Discover Gab accounts dataset values |
| `GET` | `/datasets/gab-accounts/items/{id}` | `datasets-gab-accounts-item` | Get one stored Gab account |
| `GET` | `/datasets/gab-accounts/search` | `datasets-gab-accounts-search` | Search the Gab accounts dataset |
| `GET` | `/datasets/gab-groups/facets` | `datasets-gab-groups-facets` | Discover Gab groups dataset values |
| `GET` | `/datasets/gab-groups/items/{id}` | `datasets-gab-groups-item` | Get one stored Gab group |
| `GET` | `/datasets/gab-groups/search` | `datasets-gab-groups-search` | Search the Gab groups dataset |
| `GET` | `/datasets/github-users/facets` | `datasets-github-users-facets` | Facet the GitHub users dataset |
| `GET` | `/datasets/github-users/items/{login}` | `datasets-github-users-item` | Get a GitHub user from the dataset |
| `GET` | `/datasets/github-users/nearby` | `datasets-github-users-nearby` | Search nearby GitHub users |
| `GET` | `/datasets/github-users/search` | `datasets-github-users-search` | Search the GitHub users dataset |
| `GET` | `/datasets/goodreads-authors/facets` | `datasets-goodreads-authors-facets` | Facet Goodreads authors dataset |
| `GET` | `/datasets/goodreads-authors/items/{id}` | `datasets-goodreads-authors-item` | Get a Goodreads author from dataset |
| `GET` | `/datasets/goodreads-authors/search` | `datasets-goodreads-authors-search` | Search Goodreads authors dataset |
| `GET` | `/datasets/goodreads-books/facets` | `datasets-goodreads-books-facets` | Facet Goodreads books dataset |
| `GET` | `/datasets/goodreads-books/items/{id}` | `datasets-goodreads-books-item` | Get a Goodreads book from dataset |
| `GET` | `/datasets/goodreads-books/search` | `datasets-goodreads-books-search` | Search Goodreads books dataset |
| `GET` | `/datasets/google-map-businesses/facets` | `datasets-google-map-businesses-facets` | Facet stored Google Maps businesses |
| `GET` | `/datasets/google-map-businesses/items/{place_id}` | `datasets-google-map-businesses-item` | Get a stored Google Maps business |
| `GET` | `/datasets/google-map-businesses/nearby` | `datasets-google-map-businesses-nearby` | Search nearby stored Google Maps businesses |
| `GET` | `/datasets/google-map-businesses/search` | `datasets-google-map-businesses-search` | Search stored Google Maps businesses |
| `GET` | `/datasets/housing-markets/facets` | `datasets-housing-markets-facets` | Facet the US housing markets dataset |
| `GET` | `/datasets/housing-markets/items/{region_type}/{table_id}` | `datasets-housing-markets-item` | Get a US housing market record from the dataset |
| `GET` | `/datasets/housing-markets/search` | `datasets-housing-markets-search` | Search the US housing markets dataset |
| `GET` | `/datasets/instagram-users/facets` | `datasets-instagram-users-facets` | Facet the Instagram users dataset |
| `GET` | `/datasets/instagram-users/items/{username}` | `datasets-instagram-users-item` | Get an Instagram user from the dataset |
| `GET` | `/datasets/instagram-users/search` | `datasets-instagram-users-search` | Search the Instagram users dataset |
| `GET` | `/datasets/jobs/companies` | `datasets-jobs-companies` | Find which companies are hiring |
| `GET` | `/datasets/jobs/companies/{id}` | `datasets-jobs-company-item` | Get a single company by board id |
| `GET` | `/datasets/jobs/facets` | `datasets-jobs-facets` | Facet the jobs dataset (hiring market aggregates) |
| `GET` | `/datasets/jobs/items/{id}` | `datasets-jobs-item` | Get a single posting from the jobs dataset |
| `GET` | `/datasets/jobs/nearby` | `datasets-jobs-nearby` | Find postings near a coordinate |
| `GET` | `/datasets/jobs/search` | `datasets-jobs-search` | Search the jobs dataset (all companies' live postings) |
| `GET` | `/datasets/journalists/facets` | `datasets-journalists-facets` | Facet the journalists dataset |
| `GET` | `/datasets/journalists/items/{outlet}/{slug}` | `datasets-journalists-item` | Get a journalist from the journalists dataset |
| `GET` | `/datasets/journalists/search` | `datasets-journalists-search` | Search the journalists dataset |
| `GET` | `/datasets/linkedin-companies/facets` | `datasets-linkedin-companies-facets` | Facet the LinkedIn companies dataset |
| `GET` | `/datasets/linkedin-companies/items/{id}` | `datasets-linkedin-companies-item` | Get a LinkedIn company from the dataset |
| `GET` | `/datasets/linkedin-companies/search` | `datasets-linkedin-companies-search` | Search the LinkedIn companies dataset |
| `GET` | `/datasets/linkedin-products/facets` | `datasets-linkedin-products-facets` | Facet the LinkedIn products dataset |
| `GET` | `/datasets/linkedin-products/items/{id}` | `datasets-linkedin-products-item` | Get a LinkedIn product from the dataset |
| `GET` | `/datasets/linkedin-products/search` | `datasets-linkedin-products-search` | Search the LinkedIn products dataset |
| `GET` | `/datasets/linkedin-showcases/facets` | `datasets-linkedin-showcases-facets` | Facet the LinkedIn Showcase pages dataset |
| `GET` | `/datasets/linkedin-showcases/items/{id}` | `datasets-linkedin-showcases-item` | Get a LinkedIn Showcase page from the dataset |
| `GET` | `/datasets/linkedin-showcases/search` | `datasets-linkedin-showcases-search` | Search the LinkedIn Showcase pages dataset |
| `GET` | `/datasets/llms/facets` | `datasets-llms-facets` | Facet the AI-readiness (llms.txt) dataset |
| `GET` | `/datasets/llms/items/{domain}` | `datasets-llms-item` | Get a site from the AI-readiness (llms.txt) dataset |
| `GET` | `/datasets/llms/search` | `datasets-llms-search` | Search the AI-readiness (llms.txt) dataset |
| `GET` | `/datasets/microsoft-store-apps/facets` | `datasets-microsoft-store-apps-facets` | Discover Microsoft Store apps dataset values |
| `GET` | `/datasets/microsoft-store-apps/items/{product_id}` | `datasets-microsoft-store-apps-item` | Get one product from the Microsoft Store apps dataset |
| `GET` | `/datasets/microsoft-store-apps/search` | `datasets-microsoft-store-apps-search` | Search the Microsoft Store apps dataset |
| `GET` | `/datasets/numbeo-cities/facets` | `datasets-numbeo-cities-facets` | Facet the Numbeo cities dataset |
| `GET` | `/datasets/numbeo-cities/items/{slug}` | `datasets-numbeo-cities-item` | Get a Numbeo city from the dataset |
| `GET` | `/datasets/numbeo-cities/search` | `datasets-numbeo-cities-search` | Search the Numbeo cities dataset |
| `GET` | `/datasets/numbeo-countries/items/{country}` | `datasets-numbeo-countries-item` | Get a Numbeo country from the dataset |
| `GET` | `/datasets/numbeo-countries/search` | `datasets-numbeo-countries-search` | Search the Numbeo countries dataset |
| `GET` | `/datasets/pitchbook-advisors/facets` | `datasets-pitchbook-advisors-facets` | Facet PitchBook advisors dataset |
| `GET` | `/datasets/pitchbook-advisors/items/{id}` | `datasets-pitchbook-advisors-item` | Get a PitchBook advisor from dataset |
| `GET` | `/datasets/pitchbook-advisors/search` | `datasets-pitchbook-advisors-search` | Search PitchBook advisors dataset |
| `GET` | `/datasets/pitchbook-companies/facets` | `datasets-pitchbook-companies-facets` | Facet PitchBook companies dataset |
| `GET` | `/datasets/pitchbook-companies/items/{id}` | `datasets-pitchbook-companies-item` | Get a PitchBook company from dataset |
| `GET` | `/datasets/pitchbook-companies/search` | `datasets-pitchbook-companies-search` | Search PitchBook companies dataset |
| `GET` | `/datasets/pitchbook-funds/facets` | `datasets-pitchbook-funds-facets` | Facet PitchBook funds dataset |
| `GET` | `/datasets/pitchbook-funds/items/{id}` | `datasets-pitchbook-funds-item` | Get a PitchBook fund from dataset |
| `GET` | `/datasets/pitchbook-funds/search` | `datasets-pitchbook-funds-search` | Search PitchBook funds dataset |
| `GET` | `/datasets/pitchbook-investors/facets` | `datasets-pitchbook-investors-facets` | Facet PitchBook investors dataset |
| `GET` | `/datasets/pitchbook-investors/items/{id}` | `datasets-pitchbook-investors-item` | Get a PitchBook investor from dataset |
| `GET` | `/datasets/pitchbook-investors/search` | `datasets-pitchbook-investors-search` | Search PitchBook investors dataset |
| `GET` | `/datasets/pitchbook-limited-partners/facets` | `datasets-pitchbook-limited-partners-facets` | Facet PitchBook limited partners dataset |
| `GET` | `/datasets/pitchbook-limited-partners/items/{id}` | `datasets-pitchbook-limited-partners-item` | Get a PitchBook limited partner from dataset |
| `GET` | `/datasets/pitchbook-limited-partners/search` | `datasets-pitchbook-limited-partners-search` | Search PitchBook limited partners dataset |
| `GET` | `/datasets/playstation-games/facets` | `datasets-playstation-games-facets` | Facet PlayStation games dataset |
| `GET` | `/datasets/playstation-games/items/{product_id}` | `datasets-playstation-games-item` | Get a PlayStation game from dataset |
| `GET` | `/datasets/playstation-games/search` | `datasets-playstation-games-search` | Search PlayStation games dataset |
| `GET` | `/datasets/producthunt-makers/facets` | `datasets-producthunt-makers-facets` | Facet the Product Hunt makers dataset |
| `GET` | `/datasets/producthunt-makers/items/{username}` | `datasets-producthunt-makers-item` | Get a Product Hunt maker from the dataset |
| `GET` | `/datasets/producthunt-makers/search` | `datasets-producthunt-makers-search` | Search the Product Hunt makers dataset |
| `GET` | `/datasets/producthunt-products/facets` | `datasets-producthunt-products-facets` | Facet the Product Hunt products dataset |
| `GET` | `/datasets/producthunt-products/items/{slug}` | `datasets-producthunt-products-item` | Get a Product Hunt product from the dataset |
| `GET` | `/datasets/producthunt-products/search` | `datasets-producthunt-products-search` | Search the Product Hunt products dataset |
| `GET` | `/datasets/producthunt-trends/facets` | `datasets-producthunt-trends-facets` | Facet the Product Hunt trends dataset |
| `GET` | `/datasets/producthunt-trends/search` | `datasets-producthunt-trends-search` | Search the Product Hunt trends dataset |
| `GET` | `/datasets/reddit-trending/facets` | `datasets-reddit-trending-facets` | Discover values in the Reddit trending dataset |
| `GET` | `/datasets/reddit-trending/items/{post_uid}` | `datasets-reddit-trending-item` | Get one Reddit trending-post record |
| `GET` | `/datasets/reddit-trending/search` | `datasets-reddit-trending-search` | Search the reddit-trending dataset |
| `GET` | `/datasets/sec-companies/facets` | `datasets-sec-companies-facets` | Facet the SEC companies dataset |
| `GET` | `/datasets/sec-companies/financials/{cik}` | `datasets-sec-companies-financials` | Get a SEC company's financial-statement history |
| `GET` | `/datasets/sec-companies/insider/{cik}` | `datasets-sec-companies-insider` | Get a SEC company's insider-transaction history |
| `GET` | `/datasets/sec-companies/items/{cik}` | `datasets-sec-companies-item` | Get a company from the SEC companies dataset |
| `GET` | `/datasets/sec-companies/search` | `datasets-sec-companies-search` | Search the SEC companies dataset |
| `GET` | `/datasets/sec-institutional-positions/facets` | `datasets-sec-institutional-positions-facets` | Facet the SEC institutional positions dataset |
| `GET` | `/datasets/sec-institutional-positions/search` | `datasets-sec-institutional-positions-search` | Search the SEC institutional positions dataset |
| `GET` | `/datasets/starbucks-stores/facets` | `datasets-starbucks-stores-facets` | Facet stored Starbucks stores |
| `GET` | `/datasets/starbucks-stores/items/{store_number}` | `datasets-starbucks-stores-item` | Get a stored Starbucks store |
| `GET` | `/datasets/starbucks-stores/nearby` | `datasets-starbucks-stores-nearby` | Find nearby stored Starbucks stores |
| `GET` | `/datasets/starbucks-stores/search` | `datasets-starbucks-stores-search` | Search the Starbucks store directory |
| `GET` | `/datasets/steam-achievements/facets` | `datasets-steam-achievements-facets` | Discover Steam achievement app ids |
| `GET` | `/datasets/steam-achievements/items/{app_id}/{name}` | `datasets-steam-achievements-item` | Get one stored Steam achievement |
| `GET` | `/datasets/steam-achievements/search` | `datasets-steam-achievements-search` | Search steam-achievements dataset |
| `GET` | `/datasets/steam-charts/facets` | `datasets-steam-charts-facets` | Discover values in the Steam charts dataset |
| `GET` | `/datasets/steam-charts/items/{chart_uid}` | `datasets-steam-charts-item` | Get one stored Steam chart row |
| `GET` | `/datasets/steam-charts/search` | `datasets-steam-charts-search` | Search the steam-charts dataset |
| `GET` | `/datasets/steam-games/facets` | `datasets-steam-games-facets` | Facet the Steam games dataset |
| `GET` | `/datasets/steam-games/items/{appid}` | `datasets-steam-games-item` | Get a Steam game from the dataset |
| `GET` | `/datasets/steam-games/search` | `datasets-steam-games-search` | Search the Steam games dataset |
| `GET` | `/datasets/steam-news/facets` | `datasets-steam-news-facets` | Discover Steam news app ids |
| `GET` | `/datasets/steam-news/items/{app_id}/{gid}` | `datasets-steam-news-item` | Get one stored Steam news item |
| `GET` | `/datasets/steam-news/search` | `datasets-steam-news-search` | Search the steam-news dataset |
| `GET` | `/datasets/steam-playercounts/facets` | `datasets-steam-playercounts-facets` | Discover Steam player-count app and date values |
| `GET` | `/datasets/steam-playercounts/items/{app_id}/{snapshot_date}` | `datasets-steam-playercounts-item` | Get one stored Steam player-count point |
| `GET` | `/datasets/steam-playercounts/search` | `datasets-steam-playercounts-search` | Search steam-playercounts dataset |
| `GET` | `/datasets/steam-prices/facets` | `datasets-steam-prices-facets` | Discover Steam price snapshot values |
| `GET` | `/datasets/steam-prices/items/{app_id}/{snapshot_date}` | `datasets-steam-prices-item` | Get one stored Steam price record |
| `GET` | `/datasets/steam-prices/search` | `datasets-steam-prices-search` | Search the steam-prices dataset |
| `GET` | `/datasets/steam-reviews/facets` | `datasets-steam-reviews-facets` | Discover Steam review values |
| `GET` | `/datasets/steam-reviews/items/{app_id}/{recommendation_id}` | `datasets-steam-reviews-item` | Get one stored Steam review |
| `GET` | `/datasets/steam-reviews/search` | `datasets-steam-reviews-search` | Search the steam-reviews dataset |
| `GET` | `/datasets/substack/facets` | `datasets-substack-facets` | Discover Substack dataset values |
| `GET` | `/datasets/substack/items/{uid}` | `datasets-substack-item` | Get one stored Substack profile or publication |
| `GET` | `/datasets/substack/search` | `datasets-substack-search` | Search the stored Substack dataset |
| `GET` | `/datasets/techstack/facets` | `datasets-techstack-facets` | Facet the website tech-stack dataset |
| `GET` | `/datasets/techstack/items/{domain}` | `datasets-techstack-item` | Get a site from the website tech-stack dataset |
| `GET` | `/datasets/techstack/search` | `datasets-techstack-search` | Search the website tech-stack dataset |
| `GET` | `/datasets/threads-users/facets` | `datasets-threads-users-facets` | Discover Threads users dataset values |
| `GET` | `/datasets/threads-users/items/{username}` | `datasets-threads-users-item` | Get one stored Threads profile |
| `GET` | `/datasets/threads-users/search` | `datasets-threads-users-search` | Search the Threads users dataset |
| `GET` | `/datasets/trustmrr/facets` | `datasets-trustmrr-facets` | Facet the TrustMRR dataset |
| `GET` | `/datasets/trustmrr/history/{slug}` | `datasets-trustmrr-history` | Get a TrustMRR startup's daily history |
| `GET` | `/datasets/trustmrr/items/{slug}` | `datasets-trustmrr-item` | Get a TrustMRR startup from the dataset |
| `GET` | `/datasets/trustmrr/search` | `datasets-trustmrr-search` | Search the TrustMRR dataset |
| `GET` | `/datasets/trustpilot-businesses/facets` | `datasets-trustpilot-businesses-facets` | Discover Trustpilot businesses dataset values |
| `GET` | `/datasets/trustpilot-businesses/items/{id}` | `datasets-trustpilot-businesses-item` | Get one stored Trustpilot business |
| `GET` | `/datasets/trustpilot-businesses/search` | `datasets-trustpilot-businesses-search` | Search the Trustpilot businesses dataset |
| `GET` | `/datasets/truthsocial-accounts/facets` | `datasets-truthsocial-accounts-facets` | Discover Truth Social accounts dataset values |
| `GET` | `/datasets/truthsocial-accounts/items/{id}` | `datasets-truthsocial-accounts-item` | Get one stored Truth Social account |
| `GET` | `/datasets/truthsocial-accounts/search` | `datasets-truthsocial-accounts-search` | Search the Truth Social accounts dataset |
| `GET` | `/datasets/twitch-streamers/facets` | `datasets-twitch-streamers-facets` | Discover Twitch streamers dataset values |
| `GET` | `/datasets/twitch-streamers/items/{id}` | `datasets-twitch-streamers-item` | Get one stored Twitch streamer |
| `GET` | `/datasets/twitch-streamers/search` | `datasets-twitch-streamers-search` | Search the Twitch streamers dataset |
| `GET` | `/datasets/vehicle-listings/facets` | `datasets-vehicle-listings-facets` | Facet vehicle listings dataset |
| `GET` | `/datasets/vehicle-listings/items/{id}` | `datasets-vehicle-listings-item` | Get a vehicle listing from dataset |
| `GET` | `/datasets/vehicle-listings/price-history/{id}` | `datasets-vehicle-listings-price-history` | Get a vehicle listing's price history |
| `GET` | `/datasets/vehicle-listings/search` | `datasets-vehicle-listings-search` | Search vehicle listings dataset |
| `GET` | `/datasets/x-users/facets` | `datasets-x-users-facets` | Facet the X users dataset |
| `GET` | `/datasets/x-users/items/{username}` | `datasets-x-users-item` | Get an X user from the dataset |
| `GET` | `/datasets/x-users/search` | `datasets-x-users-search` | Search the X users dataset |
| `GET` | `/datasets/xbox-games/facets` | `datasets-xbox-games-facets` | Discover Xbox games dataset values |
| `GET` | `/datasets/xbox-games/items/{product_id}` | `datasets-xbox-games-item` | Get one product from the Xbox games dataset |
| `GET` | `/datasets/xbox-games/search` | `datasets-xbox-games-search` | Search the Xbox games dataset |
| `GET` | `/datasets/youtube-creators/facets` | `datasets-youtube-creators-facets` | Facet the YouTube creators dataset |
| `GET` | `/datasets/youtube-creators/items/{channel_id}` | `datasets-youtube-creators-item` | Get a YouTube creator from the dataset |
| `GET` | `/datasets/youtube-creators/search` | `datasets-youtube-creators-search` | Search the YouTube creators dataset |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.

## Workflow helpers

[Python and JavaScript examples](https://github.com/Crawlora-org/crawlora-datasets/blob/main/WORKFLOWS.md)
