import { FUTGGClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FUTGGClient({ apiKey });

  const fc27Players = await client.fc27Players({ count: 3 });
  console.log("fc27Players", fc27Players);
  const fc27Prices = await client.fc27Prices({ dataset: "player-prices-ps5-dyn" });
  console.log("fc27Prices", fc27Prices);
