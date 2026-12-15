import { DatasetsClient } from "../src/index.js";

const client = new DatasetsClient({ apiKey: "test-key" });
void client.airbnbHostsFacets({"facet": "superhost"});
void client.request("datasets-airbnb-hosts-facets", {"facet": "superhost"});
const streamResponse: Promise<Response> = client.request("datasets-airbnb-hosts-facets", {"facet": "superhost"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("datasets-airbnb-hosts-facets", {"facet": "superhost"}, { responseType: "stream" });
const directStream: Promise<Response> = client.airbnbHostsFacets({"facet": "superhost"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("datasets-airbnb-hosts-facets", {"facet": "superhost", "q": "sample", "location": "sample", "interest": "sample", "verification": "sample", "is_superhost": true, "is_home_host": true, "identity_verified": true, "min_listings": 1, "max_listings": 1, "min_reviews": 1, "min_hosting_years": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("datasets-airbnb-hosts-facets", {"facet": "superhost"}, { responseType: "text" });
void rawText;


void client.list();
void client.request("datasets-list");
// @ts-expect-error The selected operation requires its documented params.
void client.airbnbHostsFacets();
