import { DatasetsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new DatasetsClient({ apiKey });

  const list = await client.list({  });
  console.log("list", list);
  const airbnbHostsSearch = await client.airbnbHostsSearch({ location: "New York", page_size: 3 });
  console.log("airbnbHostsSearch", airbnbHostsSearch);
