# Crawlora FUT.GG API client for Java

The official Java client for Crawlora's hosted FUT.GG API. It exposes 33 endpoints covering FC 27 players, managers, prices, evolutions, objectives, and squad-building challenges. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-futgg</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-console) to get an API key.

```java
import net.crawlora.futgg.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.fc27Players(Map.ofEntries(Map.entry("count", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported FUT.GG API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-futgg/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-futgg)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-java-api-docs)
