const searches = {
  "datasets-airbnb-hosts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "identity_verified",
      "interest",
      "is_home_host",
      "is_superhost",
      "location",
      "max_listings",
      "min_hosting_years",
      "min_listings",
      "min_reviews",
      "page",
      "page_size",
      "q",
      "sort",
      "verification"
    ],
    "window": 10000
  },
  "datasets-airbnb-markets-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "active_since",
      "country",
      "group_by",
      "guest_favorite",
      "market",
      "min_listings",
      "min_rating",
      "min_review_count",
      "page",
      "page_size",
      "sort",
      "superhost"
    ],
    "window": 10000
  },
  "datasets-antibot-domains-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "block_reason",
      "category",
      "census",
      "confidence",
      "difficulty_band",
      "enforcement",
      "kind",
      "page",
      "page_size",
      "page_type",
      "protected",
      "q",
      "run_id",
      "sort",
      "vendor"
    ],
    "window": 10000
  },
  "datasets-apple-books-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "artist",
      "artist_id",
      "country",
      "currency",
      "discovery_source",
      "free",
      "genre",
      "kind",
      "min_rating",
      "min_rating_count",
      "narrator",
      "page",
      "page_size",
      "provider",
      "publisher",
      "q",
      "series",
      "sort"
    ],
    "window": 10000
  },
  "datasets-apple-maps-places-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "city",
      "country_code",
      "has_phone",
      "has_website",
      "lat",
      "lon",
      "min_rating",
      "min_rating_count",
      "page",
      "page_size",
      "postal_code",
      "q",
      "radius_m",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-apple-podcasts-shows-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "country",
      "explicitness",
      "genre",
      "genre_id",
      "min_track_count",
      "page",
      "page_size",
      "q",
      "run_id",
      "sort"
    ],
    "window": 10000
  },
  "datasets-apps-charts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "category",
      "chart_type",
      "collection",
      "country",
      "date",
      "overall",
      "page",
      "page_size",
      "platform",
      "q",
      "sort",
      "store"
    ],
    "window": 10000
  },
  "datasets-apps-reviews-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "country",
      "min_score",
      "page",
      "page_size",
      "q",
      "sort",
      "store"
    ],
    "window": 10000
  },
  "datasets-apps-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "country",
      "developer",
      "free",
      "min_rating",
      "min_reviews",
      "page",
      "page_size",
      "platforms",
      "q",
      "sort",
      "store"
    ],
    "window": 10000
  },
  "datasets-bbb-businesses-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "accredited",
      "address_country",
      "alert_title",
      "category",
      "city",
      "country",
      "entity_type",
      "has_alerts",
      "min_complaints",
      "min_rating_rank",
      "page",
      "page_size",
      "q",
      "rating",
      "run_id",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-bbb-scamtracker-reports-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "country",
      "date_from",
      "date_to",
      "max_loss",
      "min_loss",
      "page",
      "page_size",
      "q",
      "scam_type",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-boxofficemojo-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "brand",
      "franchise",
      "genre",
      "gross_band",
      "hydrated",
      "in_lifetime_top_1000",
      "is_billion_dollar",
      "lifetime_year",
      "max_domestic_share",
      "max_worldwide",
      "min_domestic",
      "min_foreign_share",
      "min_worldwide",
      "page",
      "page_size",
      "q",
      "sort",
      "title_id",
      "year"
    ],
    "window": 10000
  },
  "datasets-chrome-extensions-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "collects_data",
      "developer",
      "developer_email",
      "has_broad_host_access",
      "item_type",
      "manifest_version",
      "min_rating",
      "min_rating_count",
      "min_users",
      "page",
      "page_size",
      "permission",
      "q",
      "sort",
      "status"
    ],
    "window": null
  },
  "datasets-congress-filings-search": {
    "rows": "items",
    "cursor": true,
    "query": [
      "chamber",
      "cursor",
      "filed_from",
      "filed_to",
      "filer",
      "filing_format",
      "filing_year",
      "has_transactions",
      "office",
      "page_size",
      "parse_status",
      "q",
      "report_type",
      "sort",
      "year_kind"
    ],
    "window": null
  },
  "datasets-congress-transactions-search": {
    "rows": "items",
    "cursor": true,
    "query": [
      "amount_max",
      "amount_min",
      "asset_type",
      "chamber",
      "cursor",
      "filed_from",
      "filed_to",
      "filer",
      "filer_type",
      "filing_year",
      "has_ticker",
      "office",
      "owner",
      "page_size",
      "q",
      "report_type",
      "sort",
      "ticker",
      "transaction_from",
      "transaction_to",
      "transaction_type"
    ],
    "window": null
  },
  "datasets-creators-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "country",
      "handle",
      "has_email",
      "include_inactive",
      "max_followers",
      "min_followers",
      "niche",
      "page",
      "page_size",
      "q",
      "sort",
      "verified"
    ],
    "window": 10000
  },
  "datasets-crunchbase-organizations-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "city",
      "company_type",
      "country",
      "founder",
      "industry",
      "last_funding_type",
      "location_group",
      "number_of_employees",
      "operating_status",
      "page",
      "page_size",
      "q",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-crunchbase-people-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "city",
      "country",
      "gender",
      "min_investments",
      "organization",
      "page",
      "page_size",
      "primary_organization",
      "q",
      "region",
      "school",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-deadweb-domains-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "mode",
      "outcome",
      "page",
      "page_size",
      "park_vendor",
      "parked",
      "q",
      "reason",
      "run_id",
      "scheme",
      "sort",
      "tld"
    ],
    "window": 10000
  },
  "datasets-doordash-stores-search": {
    "rows": "items",
    "cursor": true,
    "query": [
      "city",
      "country",
      "cursor",
      "dash_pass_only",
      "lat",
      "lon",
      "max_price",
      "min_price",
      "min_rating",
      "page",
      "page_size",
      "pagination",
      "q",
      "radius_m",
      "sort",
      "state",
      "tag"
    ],
    "window": 10000
  },
  "datasets-facebook-pages-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "discovery_source",
      "has_email",
      "has_phone",
      "has_website",
      "has_whatsapp",
      "hydrated_after",
      "hydrated_before",
      "identifier",
      "max_likes",
      "min_likes",
      "page",
      "page_id",
      "page_size",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-gab-accounts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "bot",
      "country_code",
      "created_after",
      "created_before",
      "donor",
      "locked",
      "max_followers",
      "min_followers",
      "page",
      "page_size",
      "parody",
      "pro",
      "q",
      "sort",
      "username",
      "verified"
    ],
    "window": null
  },
  "datasets-gab-groups-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "archived",
      "category",
      "created_after",
      "created_before",
      "max_members",
      "min_members",
      "page",
      "page_size",
      "private",
      "q",
      "sort",
      "verified"
    ],
    "window": null
  },
  "datasets-github-users-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "active_90d",
      "city",
      "company",
      "country",
      "country_code",
      "domain",
      "has_blog",
      "has_email",
      "has_twitter",
      "hireable",
      "influence_tier",
      "is_bot",
      "is_org",
      "is_suspected_automation",
      "lat",
      "login",
      "lon",
      "max_account_age_years",
      "max_followers",
      "min_account_age_years",
      "min_followers",
      "min_rank_score",
      "min_repos",
      "page",
      "page_size",
      "q",
      "radius_m",
      "reachable",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-goodreads-authors-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "genre",
      "min_rating",
      "min_ratings_count",
      "name",
      "page",
      "page_size",
      "q",
      "run_id",
      "sort"
    ],
    "window": 10000
  },
  "datasets-goodreads-books-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "author",
      "author_id",
      "format",
      "genre",
      "isbn",
      "isbn13",
      "language",
      "max_pages",
      "max_publication_year",
      "min_pages",
      "min_publication_year",
      "min_rating",
      "min_ratings_count",
      "page",
      "page_size",
      "publisher",
      "q",
      "run_id",
      "series",
      "sort"
    ],
    "window": 10000
  },
  "datasets-google-map-businesses-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "city",
      "country",
      "county",
      "county_code",
      "has_email",
      "has_geo",
      "has_phone",
      "has_verified_email",
      "has_website",
      "lat",
      "lon",
      "min_rating",
      "min_review_count",
      "page",
      "page_size",
      "permanently_closed",
      "q",
      "radius_m",
      "sort",
      "state",
      "state_code",
      "town"
    ],
    "window": 10000
  },
  "datasets-housing-markets-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "latest",
      "max_inventory",
      "max_median_dom",
      "max_median_list_price",
      "max_median_sale_price",
      "max_price_to_income",
      "max_salary_to_buy",
      "min_homes_sold",
      "min_inventory",
      "min_median_dom",
      "min_median_list_price",
      "min_median_sale_price",
      "min_price_to_income",
      "min_salary_to_buy",
      "page",
      "page_size",
      "parent_metro_code",
      "period",
      "property_type",
      "q",
      "region_type",
      "sort",
      "state_code",
      "zip_code"
    ],
    "window": 10000
  },
  "datasets-instagram-users-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category_name",
      "crawled_after",
      "crawled_before",
      "created_after",
      "created_before",
      "has_bio",
      "has_external_url",
      "is_business_account",
      "is_verified",
      "max_followers",
      "max_ratio",
      "min_followers",
      "min_ratio",
      "page",
      "page_size",
      "q",
      "sort",
      "source_tier",
      "username"
    ],
    "window": 10000
  },
  "datasets-jobs-search": {
    "rows": "jobs",
    "cursor": false,
    "query": [
      "city",
      "company",
      "country",
      "department",
      "employment_type",
      "include_closed",
      "include_duplicates",
      "job_family",
      "location",
      "max_salary",
      "min_salary",
      "page",
      "page_size",
      "provider",
      "q",
      "remote",
      "salary_currency",
      "sort",
      "state",
      "workplace_type"
    ],
    "window": 10000
  },
  "datasets-journalists-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "contact_type",
      "email_kind",
      "min_outreach_readiness",
      "outlet",
      "page",
      "page_size",
      "q",
      "record_type",
      "role_type",
      "sort",
      "topic",
      "vertical"
    ],
    "window": 10000
  },
  "datasets-linkedin-companies-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "company_size",
      "country",
      "founded_after",
      "founded_before",
      "has_website",
      "hydrated_after",
      "hydrated_before",
      "industry",
      "max_employees",
      "max_followers",
      "min_employees",
      "min_followers",
      "page",
      "page_size",
      "q",
      "sort",
      "type",
      "website_domain",
      "website_host",
      "website_kind"
    ],
    "window": 10000
  },
  "datasets-linkedin-products-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "has_website",
      "hydrated_after",
      "hydrated_before",
      "min_featured_customers",
      "organization_id",
      "page",
      "page_size",
      "q",
      "sort",
      "website_host",
      "website_kind"
    ],
    "window": 10000
  },
  "datasets-linkedin-showcases-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "company_size",
      "country",
      "country_source",
      "founded_after",
      "founded_before",
      "has_website",
      "hydrated_after",
      "hydrated_before",
      "industry",
      "max_employees",
      "max_followers",
      "min_employees",
      "min_followers",
      "page",
      "page_size",
      "parent_company_id",
      "q",
      "sort",
      "type",
      "website_domain",
      "website_host",
      "website_kind"
    ],
    "window": 10000
  },
  "datasets-llms-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "all_ai_blocked",
      "blocks_all",
      "blocks_any",
      "bot",
      "category",
      "content_signal_train",
      "full_valid",
      "generator",
      "home_blocked",
      "injection",
      "is_infrastructure",
      "mentions_mcp",
      "mentions_openapi",
      "min_links",
      "min_train_blocked",
      "not_blocked",
      "page",
      "page_size",
      "placeholder",
      "q",
      "reachable",
      "robots_default",
      "robots_state",
      "run_id",
      "sort",
      "source_kind",
      "state",
      "text",
      "tld",
      "valid"
    ],
    "window": 10000
  },
  "datasets-microsoft-store-apps-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "allowed_platform",
      "capability",
      "category",
      "free",
      "kind",
      "language",
      "max_price",
      "max_release_year",
      "media_type",
      "min_price",
      "min_rating",
      "min_rating_count",
      "min_release_year",
      "page",
      "page_size",
      "platform",
      "product_type",
      "publisher",
      "publisher_id",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-numbeo-cities-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "country",
      "max_cost_of_living_index",
      "max_crime_index",
      "max_pollution_index",
      "max_traffic_index",
      "min_cost_of_living_index",
      "min_crime_index",
      "min_health_care_index",
      "min_quality_of_life_index",
      "min_safety_index",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-numbeo-countries-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "max_cost_of_living_index",
      "max_crime_index",
      "max_pollution_index",
      "max_traffic_index",
      "min_cost_of_living_index",
      "min_crime_index",
      "min_health_care_index",
      "min_quality_of_life_index",
      "min_safety_index",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-pitchbook-advisors-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "hq_country",
      "hq_state",
      "max_year_founded",
      "min_year_founded",
      "page",
      "page_size",
      "q",
      "run_id",
      "service_type",
      "sort"
    ],
    "window": 10000
  },
  "datasets-pitchbook-companies-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "financing_status",
      "hq_country",
      "hq_state",
      "max_year_founded",
      "min_investor_count",
      "min_year_founded",
      "ownership_status",
      "page",
      "page_size",
      "primary_industry",
      "q",
      "run_id",
      "sort",
      "status"
    ],
    "window": 10000
  },
  "datasets-pitchbook-funds-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "fund_status",
      "fund_strategy",
      "max_vintage_year",
      "min_vintage_year",
      "page",
      "page_size",
      "q",
      "run_id",
      "sort"
    ],
    "window": 10000
  },
  "datasets-pitchbook-investors-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "hq_country",
      "hq_state",
      "investor_type",
      "min_exits_count",
      "min_portfolio_count",
      "page",
      "page_size",
      "q",
      "run_id",
      "sort",
      "status"
    ],
    "window": 10000
  },
  "datasets-pitchbook-limited-partners-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "hq_country",
      "hq_state",
      "institution_type",
      "max_year_founded",
      "min_year_founded",
      "page",
      "page_size",
      "q",
      "run_id",
      "sort"
    ],
    "window": 10000
  },
  "datasets-playstation-games-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "branding",
      "classification",
      "coming_soon",
      "concept_id",
      "content_descriptor",
      "content_rating",
      "genre",
      "is_addon",
      "is_free",
      "is_tied_to_subscription",
      "max_price_value",
      "max_release_year",
      "min_discount_pct",
      "min_price_value",
      "min_release_year",
      "min_star_count",
      "min_star_rating",
      "np_title_id",
      "on_sale",
      "page",
      "page_size",
      "platform",
      "price_tier",
      "publisher",
      "q",
      "region",
      "run_id",
      "sort"
    ],
    "window": 10000
  },
  "datasets-producthunt-makers-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "min_products",
      "min_total_votes",
      "page",
      "page_size",
      "q",
      "sort",
      "topic"
    ],
    "window": 10000
  },
  "datasets-producthunt-products-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "has_website",
      "is_online",
      "launched_after",
      "launched_before",
      "maker",
      "min_rating",
      "min_votes",
      "page",
      "page_size",
      "pricing_type",
      "q",
      "sort",
      "topic"
    ],
    "window": 10000
  },
  "datasets-producthunt-trends-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "group_by",
      "launched_after",
      "launched_before",
      "min_launches",
      "min_votes",
      "page",
      "page_size",
      "sort",
      "topic"
    ],
    "window": 10000
  },
  "datasets-reddit-trending-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "date",
      "page",
      "page_size",
      "q",
      "sort",
      "subreddit"
    ],
    "window": 10000
  },
  "datasets-sec-companies-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "cik",
      "entity_type",
      "exchange",
      "form_filed",
      "has_financials",
      "max_revenue",
      "min_insider_txn_count_90d",
      "min_net_income",
      "min_revenue",
      "min_total_assets",
      "page",
      "page_size",
      "q",
      "reporting_currency",
      "sic",
      "sic_description",
      "sort",
      "state_of_incorporation",
      "ticker"
    ],
    "window": 10000
  },
  "datasets-sec-institutional-positions-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "cusip",
      "issuer_name",
      "manager_cik",
      "page",
      "page_size",
      "sort"
    ],
    "window": 10000
  },
  "datasets-starbucks-stores-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "amenity",
      "city",
      "country",
      "lat",
      "lon",
      "market",
      "page",
      "page_size",
      "q",
      "radius_m",
      "sort",
      "state"
    ],
    "window": 10000
  },
  "datasets-steam-achievements-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "page",
      "page_size",
      "sort"
    ],
    "window": 10000
  },
  "datasets-steam-charts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "chart",
      "country",
      "date",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-steam-games-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "developer",
      "genre",
      "is_free",
      "linux",
      "mac",
      "max_price_cents",
      "max_release_year",
      "min_ccu",
      "min_metacritic",
      "min_owners",
      "min_positive",
      "min_price_cents",
      "min_release_year",
      "min_review_score",
      "min_total_reviews",
      "on_sale",
      "owners_bucket",
      "page",
      "page_size",
      "price_tier",
      "publisher",
      "q",
      "review_tier",
      "run_id",
      "sort",
      "tag",
      "type",
      "windows"
    ],
    "window": 10000
  },
  "datasets-steam-news-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": 10000
  },
  "datasets-steam-playercounts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "date",
      "page",
      "page_size",
      "sort"
    ],
    "window": 10000
  },
  "datasets-steam-prices-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "date",
      "page",
      "page_size",
      "sort"
    ],
    "window": 10000
  },
  "datasets-steam-reviews-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "app_id",
      "language",
      "page",
      "page_size",
      "q",
      "sort",
      "voted_up"
    ],
    "window": 10000
  },
  "datasets-substack-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "identifier",
      "kind",
      "language",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": null
  },
  "datasets-techstack-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "any_of",
      "category",
      "cdn",
      "cms",
      "ecommerce",
      "has_captcha",
      "is_infrastructure",
      "min_tech_count",
      "not",
      "page",
      "page_size",
      "q",
      "reachable",
      "render_tier",
      "run_id",
      "seed_source",
      "server_language",
      "sort",
      "technology",
      "tld",
      "web_server"
    ],
    "window": 10000
  },
  "datasets-threads-users-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "discovery_source",
      "hydrated_within_days",
      "max_followers",
      "min_followers",
      "min_threads",
      "page",
      "page_size",
      "q",
      "sort",
      "username"
    ],
    "window": null
  },
  "datasets-trustmrr-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "business_type",
      "category",
      "channel",
      "country",
      "is_sponsored",
      "listing_tier",
      "max_asking_price",
      "max_mrr",
      "max_multiple",
      "min_ahrefs_dr",
      "min_asking_price",
      "min_growth",
      "min_mrr",
      "min_revenue",
      "min_revenue_30d",
      "min_traffic",
      "on_sale",
      "page",
      "page_size",
      "payment_provider",
      "q",
      "slug",
      "sort",
      "status",
      "target_audience",
      "tech"
    ],
    "window": 10000
  },
  "datasets-trustpilot-businesses-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "country",
      "domain",
      "include_unlisted",
      "min_reviews",
      "min_trust_score",
      "page",
      "page_size",
      "q",
      "sort"
    ],
    "window": null
  },
  "datasets-truthsocial-accounts-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "active_within_days",
      "bot",
      "created_after",
      "created_before",
      "discovered_via",
      "max_followers",
      "min_followers",
      "page",
      "page_size",
      "premium",
      "q",
      "sort",
      "username",
      "verified"
    ],
    "window": null
  },
  "datasets-twitch-streamers-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "affiliate",
      "game",
      "has_email",
      "has_social",
      "language",
      "login",
      "max_followers",
      "min_followers",
      "page",
      "page_size",
      "partner",
      "q",
      "sort",
      "streamed_within_days",
      "team"
    ],
    "window": null
  },
  "datasets-vehicle-listings-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "body_style",
      "drive_type",
      "fuel_type",
      "is_price_reduced",
      "make",
      "max_mileage",
      "max_price",
      "max_year",
      "min_price",
      "min_year",
      "model",
      "page",
      "page_size",
      "q",
      "run_id",
      "seller_type",
      "sort",
      "source",
      "state",
      "transmission",
      "trim",
      "vin"
    ],
    "window": 10000
  },
  "datasets-x-users-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "crawled_after",
      "crawled_before",
      "created_after",
      "created_before",
      "has_bio",
      "has_external_url",
      "is_blue_verified",
      "max_followers",
      "max_ratio",
      "min_followers",
      "min_ratio",
      "page",
      "page_size",
      "q",
      "sort",
      "source_tier",
      "username"
    ],
    "window": 10000
  },
  "datasets-xbox-games-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "category",
      "content_descriptor",
      "content_rating",
      "has_add_ons",
      "in_subscription",
      "is_free",
      "is_preorder",
      "max_price",
      "max_release_year",
      "min_price",
      "min_rating",
      "min_rating_count",
      "min_release_year",
      "on_sale",
      "page",
      "page_size",
      "platform",
      "product_kind",
      "publisher",
      "q",
      "sort",
      "subscription_id"
    ],
    "window": 10000
  },
  "datasets-youtube-creators-search": {
    "rows": "items",
    "cursor": false,
    "query": [
      "channel_id",
      "discovery_source",
      "followers_count_available",
      "has_bio",
      "has_links",
      "hydrated_after",
      "hydrated_before",
      "joined_after",
      "joined_before",
      "max_followers",
      "max_videos",
      "max_views",
      "min_followers",
      "min_videos",
      "min_views",
      "page",
      "page_size",
      "q",
      "region",
      "sort",
      "videos_count_available",
      "views_count_available"
    ],
    "window": 10000
  }
};

export async function* datasetPages(client, operation, query = {}, {
  pageSize = 100, checkpoint, since, key, seenIds = [], signal,
} = {}) {
  const meta = Object.hasOwn(searches, operation) && searches[operation];
  if (!meta) throw new RangeError(`Unsupported dataset search operation: ${operation}`);
  if (!Number.isInteger(pageSize) || pageSize < 1 || pageSize > 100) {
    throw new RangeError("pageSize must be an integer from 1 to 100");
  }
  const params = { ...query };
  if (since) {
    const [field, value] = since;
    if (!/_(after|since)$/.test(field) || !value || Object.hasOwn(params, field)) {
      throw new RangeError("since requires an unused documented lower-bound filter and value");
    }
    params[field] = value;
  }
  for (const field of Object.keys(params)) {
    if (!meta.query.includes(field) || ["page", "page_size", "cursor", "pagination"].includes(field)) {
      throw new RangeError(`Invalid dataset filter: ${field}`);
    }
  }
  params.page_size = pageSize;
  if (meta.query.includes("pagination")) params.pagination = "cursor";
  let position = meta.cursor ? "" : 1;
  if (checkpoint) {
    const canonical = value => JSON.stringify(Object.entries(value).sort(([left], [right]) => left.localeCompare(right)));
    if (checkpoint.operation !== operation || canonical(checkpoint.query) !== canonical(params)) {
      throw new RangeError("Checkpoint requires the original operation and query");
    }
    position = checkpoint.position;
    if (position !== null && !(meta.cursor ? typeof position === "string" : Number.isInteger(position) && position >= 1)) {
      throw new RangeError("Invalid checkpoint position");
    }
  }

  const seen = new Set(key === undefined ? [] : seenIds);
  const requested = new Set();
  while (position !== null) {
    signal?.throwIfAborted();
    const request = { ...params };
    if (!meta.cursor) request.page = position;
    else if (position) request.cursor = position;
    requested.add(position);
    const { data } = await client.request(operation, request, { signal });
    const items = data[meta.rows];
    if (!Array.isArray(items) || items.some(row => !row || typeof row !== "object" || Array.isArray(row))) {
      throw new TypeError("Expected a dataset response containing a list of records");
    }
    let truncated = false;
    if (meta.cursor) {
      position = data.next_cursor || null;
      if ((position !== null && (typeof position !== "string" || requested.has(position))) ||
          (data.has_more && position === null)) {
        throw new Error("Dataset returned an invalid continuation cursor");
      }
    } else {
      const count = data.page_size;
      const more = items.length > 0 && ((position - 1) * count + items.length) < data.total;
      truncated = Boolean(more && meta.window && (position + 1) * count > meta.window);
      position = more && !truncated ? position + 1 : null;
    }

    const rows = items.filter(row => {
      if (key === undefined) return true;
      const id = typeof key === "function" ? key(row) : Object.hasOwn(row, key) ? row[key] : undefined;
      if (!(typeof id === "string" && id.length > 0) && !Number.isSafeInteger(id)) {
        throw new TypeError("Dataset deduplication requires a string or safe integer ID for every row");
      }
      if (seen.has(id)) return false;
      seen.add(id);
      return true;
    });
    yield { rows, truncated, checkpoint: { operation, query: { ...params }, position } };
  }
}

export async function* datasetRows(pages) {
  for await (const page of pages) {
    yield* page.rows;
    if (page.truncated) throw new Error("Dataset search hit its offset window. Narrow the filters and rerun.");
  }
}

export async function* datasetJsonl(rows) {
  for await (const row of rows) yield JSON.stringify(row) + "\n";
}

export async function* datasetCsv(rows, columns, { header = true } = {}) {
  if (!columns.length) throw new RangeError("CSV requires explicit column names");
  const cell = value => {
    const text = value == null ? "" : typeof value === "object" ? JSON.stringify(value) : String(value);
    return /[,"\r\n]/.test(text) ? '"' + text.replaceAll('"', '""') + '"' : text;
  };
  const line = values => values.map(cell).join(",") + "\r\n";
  if (header) yield line(columns);
  for await (const row of rows) yield line(columns.map(column => Object.hasOwn(row, column) ? row[column] : undefined));
}
