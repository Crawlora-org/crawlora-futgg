# @crawlora-org/futgg — FUT.GG API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted FUT.GG API.
It exposes 33 API endpoints for FC 27 players, managers, prices, evolutions, objectives, and squad-building challenges through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-homepage). It does not run a browser or scrape FUT.GG locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by FUT.GG or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-pricing)

## Install

```sh
npm install @crawlora-org/futgg
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { FUTGGClient } from "@crawlora-org/futgg";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FUTGGClient({ apiKey });
const result1 = await client.fc27Players({ count: 3 });
console.log(result1);
const result2 = await client.fc27Prices({ dataset: "player-prices-ps5-dyn" });
console.log(result2);
```

The client also exports `Client` as an alias for `FUTGGClient`. Operation
methods are available directly in camelCase and through the `futgg`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-futgg/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-futgg/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported FUT.GG API endpoints

This package exposes each route below as a direct method and through the `futgg` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-futgg/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/futgg/fc27/campaign-squads` | `futgg-fc27-campaign-squads` | Discover published FC27 campaign squads |
| `GET` | `/futgg/fc27/catalog` | `futgg-fc27-catalog` | Discover FC27 native card catalogs |
| `GET` | `/futgg/fc27/cheapest-by-rating` | `futgg-fc27-cheapest-by-rating` | Get the cheapest FC27 card at each rating |
| `GET` | `/futgg/fc27/cheapest-price-per-rating` | `futgg-fc27-cheapest-price-per-rating` | Get the cheapest FC27 price at each rating |
| `GET` | `/futgg/fc27/chemistry-style-roles` | `futgg-fc27-chemistry-style-roles` | Read the published FC27 chemistry-style role dataset |
| `GET` | `/futgg/fc27/definitions` | `futgg-fc27-definitions` | Get native FC27 card definitions |
| `GET` | `/futgg/fc27/evolutions` | `futgg-fc27-evolutions` | Browse FC27 evolution metadata |
| `GET` | `/futgg/fc27/evolutions/{slug}` | `futgg-fc27-evolution` | Read FC27 evolution detail |
| `GET` | `/futgg/fc27/gg-rating-ranks` | `futgg-fc27-gg-rating-ranks` | Get FC27 published GG-rating rank histograms |
| `GET` | `/futgg/fc27/gg-ratings` | `futgg-fc27-gg-ratings` | Get FC27 published GG ratings |
| `GET` | `/futgg/fc27/manager-facets` | `futgg-fc27-manager-facets` | Discover FC27 manager filter values |
| `GET` | `/futgg/fc27/manager-leagues` | `futgg-fc27-manager-leagues` | Read FC27 manager league modifiers |
| `GET` | `/futgg/fc27/managers` | `futgg-fc27-managers` | List FC27 managers using native market filters |
| `GET` | `/futgg/fc27/managers/{id}` | `futgg-fc27-manager` | Read a native FC27 manager item |
| `GET` | `/futgg/fc27/misc-prices` | `futgg-fc27-misc-prices` | Read FC27 manager and consumable price observations |
| `GET` | `/futgg/fc27/objective-categories` | `futgg-fc27-objective-categories` | Discover FC27 objective group categories |
| `GET` | `/futgg/fc27/objectives` | `futgg-fc27-objective-groups` | Browse FC27 objective groups |
| `GET` | `/futgg/fc27/objectives/by-ea/{id}` | `futgg-fc27-objective-group-by-ea` | Read FC27 objective group by EA group ID |
| `GET` | `/futgg/fc27/objectives/by-objective/{id}` | `futgg-fc27-objective-group-by-objective` | Read FC27 parent group by EA objective ID |
| `GET` | `/futgg/fc27/objectives/{slug}` | `futgg-fc27-objective-group` | Read FC27 objective group detail |
| `GET` | `/futgg/fc27/player-sorts` | `futgg-fc27-player-sorts` | Discover native FC27 player sorts |
| `GET` | `/futgg/fc27/players` | `futgg-fc27-players` | Search native FC27 player cards |
| `GET` | `/futgg/fc27/price-index` | `futgg-fc27-price-index` | Get FC27 published card-price index |
| `GET` | `/futgg/fc27/price-range-changes` | `futgg-fc27-price-range-changes` | Read FC27 transfer-market price-range changes |
| `GET` | `/futgg/fc27/prices` | `futgg-fc27-prices` | Get FC27 published card prices |
| `GET` | `/futgg/fc27/recent-changes` | `futgg-fc27-recent-changes` | List recent FC27 player changes |
| `GET` | `/futgg/fc27/rush` | `futgg-fc27-rush` | List FC27 Rush modes |
| `GET` | `/futgg/fc27/sbc/categories` | `futgg-fc27-sbc-categories` | Discover FC27 SBC categories |
| `GET` | `/futgg/fc27/sbc/sets` | `futgg-fc27-sbc-sets` | Browse FC27 squad building challenges |
| `GET` | `/futgg/fc27/sbc/sets/by-challenge/{id}` | `futgg-fc27-sbc-set-by-challenge` | Read FC27 parent SBC set by EA challenge ID |
| `GET` | `/futgg/fc27/sbc/sets/by-ea/{id}` | `futgg-fc27-sbc-set-by-ea` | Read FC27 SBC set by EA set ID |
| `GET` | `/futgg/fc27/sbc/sets/{slug}` | `futgg-fc27-sbc-set` | Read FC27 SBC set detail |
| `GET` | `/futgg/fc27/season-pass` | `futgg-fc27-season-pass` | Read FC27 Season Pass reward metadata |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
