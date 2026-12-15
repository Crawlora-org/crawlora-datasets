import type { DatasetsClient } from "./index.js";

export type DatasetSearch = "datasets-airbnb-hosts-search" | "datasets-airbnb-markets-search" | "datasets-antibot-domains-search" | "datasets-apple-books-search" | "datasets-apple-maps-places-search" | "datasets-apple-podcasts-shows-search" | "datasets-apps-charts-search" | "datasets-apps-reviews-search" | "datasets-apps-search" | "datasets-bbb-businesses-search" | "datasets-bbb-scamtracker-reports-search" | "datasets-boxofficemojo-search" | "datasets-chrome-extensions-search" | "datasets-congress-filings-search" | "datasets-congress-transactions-search" | "datasets-creators-search" | "datasets-crunchbase-organizations-search" | "datasets-crunchbase-people-search" | "datasets-deadweb-domains-search" | "datasets-doordash-stores-search" | "datasets-facebook-pages-search" | "datasets-gab-accounts-search" | "datasets-gab-groups-search" | "datasets-github-users-search" | "datasets-goodreads-authors-search" | "datasets-goodreads-books-search" | "datasets-google-map-businesses-search" | "datasets-housing-markets-search" | "datasets-instagram-users-search" | "datasets-jobs-search" | "datasets-journalists-search" | "datasets-linkedin-companies-search" | "datasets-linkedin-products-search" | "datasets-linkedin-showcases-search" | "datasets-llms-search" | "datasets-microsoft-store-apps-search" | "datasets-numbeo-cities-search" | "datasets-numbeo-countries-search" | "datasets-pitchbook-advisors-search" | "datasets-pitchbook-companies-search" | "datasets-pitchbook-funds-search" | "datasets-pitchbook-investors-search" | "datasets-pitchbook-limited-partners-search" | "datasets-playstation-games-search" | "datasets-producthunt-makers-search" | "datasets-producthunt-products-search" | "datasets-producthunt-trends-search" | "datasets-reddit-trending-search" | "datasets-sec-companies-search" | "datasets-sec-institutional-positions-search" | "datasets-starbucks-stores-search" | "datasets-steam-achievements-search" | "datasets-steam-charts-search" | "datasets-steam-games-search" | "datasets-steam-news-search" | "datasets-steam-playercounts-search" | "datasets-steam-prices-search" | "datasets-steam-reviews-search" | "datasets-substack-search" | "datasets-techstack-search" | "datasets-threads-users-search" | "datasets-trustmrr-search" | "datasets-trustpilot-businesses-search" | "datasets-truthsocial-accounts-search" | "datasets-twitch-streamers-search" | "datasets-vehicle-listings-search" | "datasets-x-users-search" | "datasets-xbox-games-search" | "datasets-youtube-creators-search";
export type DatasetRow = Record<string, unknown>;
export type DatasetIdentity = string | number;
type DatasetFilters = Record<string, string | number | boolean>;
type Stream<T> = Iterable<T> | AsyncIterable<T>;

export interface DatasetCheckpoint {
  operation: DatasetSearch;
  query: DatasetFilters;
  position: string | number | null;
}
export interface DatasetPage {
  rows: DatasetRow[];
  checkpoint: DatasetCheckpoint;
  truncated: boolean;
}
export interface DatasetOptions {
  pageSize?: number;
  checkpoint?: DatasetCheckpoint;
  since?: readonly [filter: string, value: string];
  key?: string | ((row: DatasetRow) => DatasetIdentity);
  seenIds?: Iterable<DatasetIdentity>;
  signal?: AbortSignal;
}
export function datasetPages(client: DatasetsClient, operation: DatasetSearch, query?: DatasetFilters,
  options?: DatasetOptions): AsyncGenerator<DatasetPage>;
export function datasetRows(pages: Stream<DatasetPage>): AsyncGenerator<DatasetRow>;
export function datasetJsonl(rows: Stream<DatasetRow>): AsyncGenerator<string>;
export function datasetCsv(rows: Stream<DatasetRow>, columns: readonly string[],
  options?: { header?: boolean }): AsyncGenerator<string>;
