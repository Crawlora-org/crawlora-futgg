# Crawlora FUT.GG API client for PHP (`crawlora/futgg`)

This PHP package calls Crawlora's hosted FUT.GG API at `https://api.crawlora.net/api/v1`. It exposes 33 endpoints covering FC 27 players, managers, prices, evolutions, objectives, and squad-building challenges. It does not call or scrape FUT.GG directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-pricing)

## Install

```sh
composer require crawlora/futgg
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Futgg\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("futgg-fc27-players", ['count' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 33 API operations.

## Supported FUT.GG API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-futgg/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-futgg). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-futgg/blob/main/docs/usage.md).
