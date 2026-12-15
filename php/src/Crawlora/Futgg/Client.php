<?php

declare(strict_types=1);

namespace Crawlora\Futgg;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'futgg';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 33;
    public const OPERATION_IDS = ["futgg-fc27-campaign-squads", "futgg-fc27-catalog", "futgg-fc27-cheapest-by-rating", "futgg-fc27-cheapest-price-per-rating", "futgg-fc27-chemistry-style-roles", "futgg-fc27-definitions", "futgg-fc27-evolution", "futgg-fc27-evolutions", "futgg-fc27-gg-rating-ranks", "futgg-fc27-gg-ratings", "futgg-fc27-manager", "futgg-fc27-manager-facets", "futgg-fc27-manager-leagues", "futgg-fc27-managers", "futgg-fc27-misc-prices", "futgg-fc27-objective-categories", "futgg-fc27-objective-group", "futgg-fc27-objective-group-by-ea", "futgg-fc27-objective-group-by-objective", "futgg-fc27-objective-groups", "futgg-fc27-player-sorts", "futgg-fc27-players", "futgg-fc27-price-index", "futgg-fc27-price-range-changes", "futgg-fc27-prices", "futgg-fc27-recent-changes", "futgg-fc27-rush", "futgg-fc27-sbc-categories", "futgg-fc27-sbc-set", "futgg-fc27-sbc-set-by-challenge", "futgg-fc27-sbc-set-by-ea", "futgg-fc27-sbc-sets", "futgg-fc27-season-pass"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"futgg-fc27-campaign-squads": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-campaign-squads", "method": "GET", "params": [], "path": "/futgg/fc27/campaign-squads", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-catalog": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-catalog", "method": "GET", "params": [], "path": "/futgg/fc27/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-cheapest-by-rating": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-cheapest-by-rating", "method": "GET", "params": [{"description": "Market platform; omission uses the native Console default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Nation eaId from the catalog", "in": "query", "name": "nation_id", "type": "integer"}, {"description": "League eaId from the catalog", "in": "query", "name": "league_id", "type": "integer"}, {"description": "Native grouped-club eaId from the catalog", "in": "query", "name": "club_id", "type": "integer"}, {"description": "Rarity eaId from the catalog", "in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values from campaign-squads; CSV OR selection, distinct from rarity/player EA IDs", "in": "query", "items": {"type": "integer"}, "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values to exclude; CSV selection", "in": "query", "items": {"type": "integer"}, "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated primary/alternative positions:0,3,5,7,10,12,14,16,18,23,25,27; OR within selection", "in": "query", "items": {"enum": [0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27], "type": "integer"}, "name": "positions", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated strong-foot codes:1 right,2 left; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native gender codes:1 male,2 female; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "gender", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native body-type codes:1,2,3,4,5,6,7,8,9,10; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "type": "integer"}, "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated possible chemistry-style codes:1 explosive,2 lengthy,3 controlled; OR within selection", "in": "query", "items": {"enum": [1, 2, 3], "type": "integer"}, "name": "accelerate_types", "type": "array"}, {"description": "Native player name search text, up to 1024 bytes", "in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native types:1 Regular (holographic),2 Pristine; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "holographic_type", "type": "array"}, {"description": "Omit for native Hide mode; true includes holographics,only restricts to holographics", "enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"description": "Native inclusive lower bound: Min OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__lte", "type": "integer"}], "path": "/futgg/fc27/cheapest-by-rating", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "nation_id", "type": "integer"}, {"in": "query", "name": "league_id", "type": "integer"}, {"in": "query", "name": "club_id", "type": "integer"}, {"in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "in": "query", "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "enum": ["0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"], "in": "query", "name": "positions", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "gender", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], "in": "query", "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3"], "in": "query", "name": "accelerate_types", "type": "array"}, {"in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "holographic_type", "type": "array"}, {"enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"in": "query", "name": "overall__gte", "type": "integer"}, {"in": "query", "name": "overall__lte", "type": "integer"}, {"in": "query", "name": "grading_score__gte", "type": "integer"}, {"in": "query", "name": "grading_score__lte", "type": "integer"}, {"in": "query", "name": "price__gte", "type": "integer"}, {"in": "query", "name": "price__lte", "type": "integer"}, {"in": "query", "name": "number_of_positions__gte", "type": "integer"}, {"in": "query", "name": "number_of_positions__lte", "type": "integer"}, {"in": "query", "name": "playstyles_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_count__lte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__lte", "type": "integer"}, {"in": "query", "name": "pc_price__gte", "type": "integer"}, {"in": "query", "name": "pc_price__lte", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-cheapest-price-per-rating": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-cheapest-price-per-rating", "method": "GET", "params": [], "path": "/futgg/fc27/cheapest-price-per-rating", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-chemistry-style-roles": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-chemistry-style-roles", "method": "GET", "params": [], "path": "/futgg/fc27/chemistry-style-roles", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-definitions": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-definitions", "method": "GET", "params": [{"description": "Comma-separated EA item IDs, 1 to 100", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/futgg/fc27/definitions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-evolution": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-evolution", "method": "GET", "params": [{"description": "Native evolution slug from listing; numeric prefix is the site evolution ID, not EA ID", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/evolutions/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-evolutions": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-evolutions", "method": "GET", "params": [{"description": "One-based source page; omission resolves native page1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native integer size; nonpositive uses source default30; ignored in full mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native evolution name search, up to1024bytes", "in": "query", "name": "name", "type": "string"}, {"description": "Native expired-list selector; explicit false preserved", "in": "query", "name": "only_expired", "type": "boolean"}, {"description": "Native option that widens source cosmetic coverage; not an exclusive type predicate", "in": "query", "name": "include_cosmetics", "type": "boolean"}, {"description": "Return source data-only full-list mode; ignores paging controls", "in": "query", "name": "no_pagination", "type": "boolean"}], "path": "/futgg/fc27/evolutions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "only_expired", "type": "boolean"}, {"in": "query", "name": "include_cosmetics", "type": "boolean"}, {"in": "query", "name": "no_pagination", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-gg-rating-ranks": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-gg-rating-ranks", "method": "GET", "params": [], "path": "/futgg/fc27/gg-rating-ranks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-gg-ratings": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-gg-ratings", "method": "GET", "params": [], "path": "/futgg/fc27/gg-ratings", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager", "method": "GET", "params": [{"description": "Native manager ID from the manager list; distinct from nation/league selectors", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/managers/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager-facets": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager-facets", "method": "GET", "params": [], "path": "/futgg/fc27/manager-facets", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager-leagues": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager-leagues", "method": "GET", "params": [], "path": "/futgg/fc27/manager-leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-managers": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-managers", "method": "GET", "params": [{"description": "Native platform; omission uses the source default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Native card quality; all is a no-filter sentinel", "enum": ["all", "bronze", "silver", "gold"], "in": "query", "name": "quality", "type": "string"}, {"description": "Native price-listing selector", "enum": ["all", "only", "hide"], "in": "query", "name": "extinct", "type": "string"}, {"description": "Native name search, at most100characters", "in": "query", "name": "q", "type": "string"}, {"description": "queryValue from manager facet nations", "in": "query", "name": "nation", "type": "integer"}, {"description": "queryValue from manager facet leagues;0is unresolved", "in": "query", "name": "league", "type": "integer"}, {"description": "Native inclusive minimum;0is explicit and affects unpriced records", "in": "query", "name": "min_price", "type": "integer"}, {"description": "Native inclusive maximum", "in": "query", "name": "max_price", "type": "integer"}, {"description": "Positive native page; out-of-range pages retain404", "in": "query", "name": "page", "type": "integer"}, {"description": "Native page size1through96", "in": "query", "name": "page_size", "type": "integer"}], "path": "/futgg/fc27/managers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"enum": ["all", "bronze", "silver", "gold"], "in": "query", "name": "quality", "type": "string"}, {"enum": ["all", "only", "hide"], "in": "query", "name": "extinct", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "nation", "type": "integer"}, {"in": "query", "name": "league", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-misc-prices": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-misc-prices", "method": "GET", "params": [{"description": "Native publication platform", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "required": true, "type": "string"}], "path": "/futgg/fc27/misc-prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-categories": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-categories", "method": "GET", "params": [], "path": "/futgg/fc27/objective-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group", "method": "GET", "params": [{"description": "Native objective group slug from listing", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/objectives/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group-by-ea": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group-by-ea", "method": "GET", "params": [{"description": "Positive EA group ID from listing eaId", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/objectives/by-ea/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group-by-objective": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group-by-objective", "method": "GET", "params": [{"description": "Positive child EA objective ID", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/objectives/by-objective/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-groups": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-groups", "method": "GET", "params": [{"description": "Native one-based page, default1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native size; nonpositive resolves default30; ignored in full mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native group category", "enum": ["coming-soon", "foundations", "seasonal", "campaigns", "live-events", "milestones", "mastery", "fc-pro"], "in": "query", "name": "category_slug", "type": "string"}, {"description": "Return native complete data-only envelope", "in": "query", "name": "no_pagination", "type": "boolean"}, {"description": "Native flag; omission and explicit presence differ as described", "in": "query", "name": "hide_expired", "type": "boolean"}, {"description": "Include source-published taskless preview metadata", "in": "query", "name": "include_unreleased", "type": "boolean"}], "path": "/futgg/fc27/objectives", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["coming-soon", "foundations", "seasonal", "campaigns", "live-events", "milestones", "mastery", "fc-pro"], "in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "no_pagination", "type": "boolean"}, {"in": "query", "name": "hide_expired", "type": "boolean"}, {"in": "query", "name": "include_unreleased", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-player-sorts": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-player-sorts", "method": "GET", "params": [{"default": "console", "description": "Native UI price-platform context", "enum": ["console", "pc"], "in": "query", "name": "platform", "type": "string"}], "path": "/futgg/fc27/player-sorts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["console", "pc"], "in": "query", "name": "platform", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-players": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-players", "method": "GET", "params": [{"description": "Nation eaId from the catalog", "in": "query", "name": "nation_id", "type": "integer"}, {"description": "League eaId from the catalog", "in": "query", "name": "league_id", "type": "integer"}, {"description": "Native grouped-club eaId from the catalog", "in": "query", "name": "club_id", "type": "integer"}, {"description": "Rarity eaId from the catalog", "in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values from campaign-squads; CSV OR selection, distinct from rarity/player EA IDs", "in": "query", "items": {"type": "integer"}, "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values to exclude; CSV selection", "in": "query", "items": {"type": "integer"}, "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated primary/alternative positions:0,3,5,7,10,12,14,16,18,23,25,27; OR within selection", "in": "query", "items": {"enum": [0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27], "type": "integer"}, "name": "positions", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated strong-foot codes:1 right,2 left; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native gender codes:1 male,2 female; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "gender", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native body-type codes:1,2,3,4,5,6,7,8,9,10; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "type": "integer"}, "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated possible chemistry-style codes:1 explosive,2 lengthy,3 controlled; OR within selection", "in": "query", "items": {"enum": [1, 2, 3], "type": "integer"}, "name": "accelerate_types", "type": "array"}, {"description": "Native player name search text, up to 1024 bytes", "in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native types:1 Regular (holographic),2 Pristine; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "holographic_type", "type": "array"}, {"description": "Omit for native Hide mode; true includes holographics,only restricts to holographics", "enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"description": "Native inclusive lower bound: Min OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__lte", "type": "integer"}, {"default": 1, "description": "Native one-based page", "in": "query", "name": "page", "type": "integer"}, {"default": 3, "description": "API result count bound, 1 to 100", "in": "query", "name": "count", "type": "integer"}, {"description": "Single native signed key from player-sorts discovery; omit for native GG-rating order", "enum": ["-attribute_acceleration", "-attribute_aggression", "-attribute_agility", "-attribute_balance", "-attribute_ball_control", "-attribute_composure", "-attribute_crossing", "-attribute_curve", "-attribute_defensive_awareness", "-attribute_dribbling", "-attribute_finishing", "-attribute_fk_accuracy", "-attribute_gk_diving", "-attribute_gk_handling", "-attribute_gk_kicking", "-attribute_gk_positioning", "-attribute_gk_reflexes", "-attribute_heading_accuracy", "-attribute_interceptions", "-attribute_jumping", "-attribute_long_passing", "-attribute_long_shots", "-attribute_penalties", "-attribute_positioning", "-attribute_reactions", "-attribute_short_passing", "-attribute_shot_power", "-attribute_sliding_tackle", "-attribute_sprint_speed", "-attribute_stamina", "-attribute_standing_tackle", "-attribute_strength", "-attribute_vision", "-attribute_volleys", "-created_at", "-current_price", "-face_defending", "-face_dribbling", "-face_pace", "-face_passing", "-face_physicality", "-face_shooting", "-gg_rating", "-gk_face_diving", "-gk_face_handling", "-gk_face_kicking", "-gk_face_positioning", "-gk_face_reflexes", "-gk_face_speed", "-grading_score", "-number_of_all_playstyles", "-number_of_playstyles", "-number_of_playstyles_plus", "-overall", "-pc_current_price", "-pos_0_gg_rating", "-pos_10_gg_rating", "-pos_12_gg_rating", "-pos_14_gg_rating", "-pos_16_gg_rating", "-pos_18_gg_rating", "-pos_23_gg_rating", "-pos_25_gg_rating", "-pos_27_gg_rating", "-pos_3_gg_rating", "-pos_5_gg_rating", "-pos_7_gg_rating", "-role_10_gg_rating", "-role_11_gg_rating", "-role_12_gg_rating", "-role_13_gg_rating", "-role_14_gg_rating", "-role_15_gg_rating", "-role_16_gg_rating", "-role_17_gg_rating", "-role_1_gg_rating", "-role_23_gg_rating", "-role_24_gg_rating", "-role_25_gg_rating", "-role_26_gg_rating", "-role_27_gg_rating", "-role_2_gg_rating", "-role_37_gg_rating", "-role_38_gg_rating", "-role_39_gg_rating", "-role_3_gg_rating", "-role_40_gg_rating", "-role_45_gg_rating", "-role_46_gg_rating", "-role_47_gg_rating", "-role_48_gg_rating", "-role_49_gg_rating", "-role_4_gg_rating", "-role_50_gg_rating", "-role_51_gg_rating", "-role_52_gg_rating", "-role_53_gg_rating", "-role_54_gg_rating", "-role_55_gg_rating", "-role_56_gg_rating", "-role_57_gg_rating", "-role_58_gg_rating", "-role_5_gg_rating", "-role_63_gg_rating", "-role_64_gg_rating", "-role_65_gg_rating", "-role_66_gg_rating", "-role_6_gg_rating", "-role_71_gg_rating", "-role_72_gg_rating", "-role_74_gg_rating", "-role_75_gg_rating", "-role_7_gg_rating", "-role_8_gg_rating", "-role_9_gg_rating", "-total_face_stats", "-total_igs", "attribute_acceleration", "attribute_aggression", "attribute_agility", "attribute_balance", "attribute_ball_control", "attribute_composure", "attribute_crossing", "attribute_curve", "attribute_defensive_awareness", "attribute_dribbling", "attribute_finishing", "attribute_fk_accuracy", "attribute_gk_diving", "attribute_gk_handling", "attribute_gk_kicking", "attribute_gk_positioning", "attribute_gk_reflexes", "attribute_heading_accuracy", "attribute_interceptions", "attribute_jumping", "attribute_long_passing", "attribute_long_shots", "attribute_penalties", "attribute_positioning", "attribute_reactions", "attribute_short_passing", "attribute_shot_power", "attribute_sliding_tackle", "attribute_sprint_speed", "attribute_stamina", "attribute_standing_tackle", "attribute_strength", "attribute_vision", "attribute_volleys", "created_at", "current_price", "face_defending", "face_dribbling", "face_pace", "face_passing", "face_physicality", "face_shooting", "gg_rating", "gk_face_diving", "gk_face_handling", "gk_face_kicking", "gk_face_positioning", "gk_face_reflexes", "gk_face_speed", "grading_score", "number_of_all_playstyles", "number_of_playstyles", "number_of_playstyles_plus", "overall", "pc_current_price", "pos_0_gg_rating", "pos_10_gg_rating", "pos_12_gg_rating", "pos_14_gg_rating", "pos_16_gg_rating", "pos_18_gg_rating", "pos_23_gg_rating", "pos_25_gg_rating", "pos_27_gg_rating", "pos_3_gg_rating", "pos_5_gg_rating", "pos_7_gg_rating", "role_10_gg_rating", "role_11_gg_rating", "role_12_gg_rating", "role_13_gg_rating", "role_14_gg_rating", "role_15_gg_rating", "role_16_gg_rating", "role_17_gg_rating", "role_1_gg_rating", "role_23_gg_rating", "role_24_gg_rating", "role_25_gg_rating", "role_26_gg_rating", "role_27_gg_rating", "role_2_gg_rating", "role_37_gg_rating", "role_38_gg_rating", "role_39_gg_rating", "role_3_gg_rating", "role_40_gg_rating", "role_45_gg_rating", "role_46_gg_rating", "role_47_gg_rating", "role_48_gg_rating", "role_49_gg_rating", "role_4_gg_rating", "role_50_gg_rating", "role_51_gg_rating", "role_52_gg_rating", "role_53_gg_rating", "role_54_gg_rating", "role_55_gg_rating", "role_56_gg_rating", "role_57_gg_rating", "role_58_gg_rating", "role_5_gg_rating", "role_63_gg_rating", "role_64_gg_rating", "role_65_gg_rating", "role_66_gg_rating", "role_6_gg_rating", "role_71_gg_rating", "role_72_gg_rating", "role_74_gg_rating", "role_75_gg_rating", "role_7_gg_rating", "role_8_gg_rating", "role_9_gg_rating", "total_face_stats", "total_igs"], "in": "query", "name": "sorts", "type": "string"}], "path": "/futgg/fc27/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "nation_id", "type": "integer"}, {"in": "query", "name": "league_id", "type": "integer"}, {"in": "query", "name": "club_id", "type": "integer"}, {"in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "in": "query", "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "enum": ["0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"], "in": "query", "name": "positions", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "gender", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], "in": "query", "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3"], "in": "query", "name": "accelerate_types", "type": "array"}, {"in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "holographic_type", "type": "array"}, {"enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"in": "query", "name": "overall__gte", "type": "integer"}, {"in": "query", "name": "overall__lte", "type": "integer"}, {"in": "query", "name": "grading_score__gte", "type": "integer"}, {"in": "query", "name": "grading_score__lte", "type": "integer"}, {"in": "query", "name": "price__gte", "type": "integer"}, {"in": "query", "name": "price__lte", "type": "integer"}, {"in": "query", "name": "number_of_positions__gte", "type": "integer"}, {"in": "query", "name": "number_of_positions__lte", "type": "integer"}, {"in": "query", "name": "playstyles_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_count__lte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__lte", "type": "integer"}, {"in": "query", "name": "pc_price__gte", "type": "integer"}, {"in": "query", "name": "pc_price__lte", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["-attribute_acceleration", "-attribute_aggression", "-attribute_agility", "-attribute_balance", "-attribute_ball_control", "-attribute_composure", "-attribute_crossing", "-attribute_curve", "-attribute_defensive_awareness", "-attribute_dribbling", "-attribute_finishing", "-attribute_fk_accuracy", "-attribute_gk_diving", "-attribute_gk_handling", "-attribute_gk_kicking", "-attribute_gk_positioning", "-attribute_gk_reflexes", "-attribute_heading_accuracy", "-attribute_interceptions", "-attribute_jumping", "-attribute_long_passing", "-attribute_long_shots", "-attribute_penalties", "-attribute_positioning", "-attribute_reactions", "-attribute_short_passing", "-attribute_shot_power", "-attribute_sliding_tackle", "-attribute_sprint_speed", "-attribute_stamina", "-attribute_standing_tackle", "-attribute_strength", "-attribute_vision", "-attribute_volleys", "-created_at", "-current_price", "-face_defending", "-face_dribbling", "-face_pace", "-face_passing", "-face_physicality", "-face_shooting", "-gg_rating", "-gk_face_diving", "-gk_face_handling", "-gk_face_kicking", "-gk_face_positioning", "-gk_face_reflexes", "-gk_face_speed", "-grading_score", "-number_of_all_playstyles", "-number_of_playstyles", "-number_of_playstyles_plus", "-overall", "-pc_current_price", "-pos_0_gg_rating", "-pos_10_gg_rating", "-pos_12_gg_rating", "-pos_14_gg_rating", "-pos_16_gg_rating", "-pos_18_gg_rating", "-pos_23_gg_rating", "-pos_25_gg_rating", "-pos_27_gg_rating", "-pos_3_gg_rating", "-pos_5_gg_rating", "-pos_7_gg_rating", "-role_10_gg_rating", "-role_11_gg_rating", "-role_12_gg_rating", "-role_13_gg_rating", "-role_14_gg_rating", "-role_15_gg_rating", "-role_16_gg_rating", "-role_17_gg_rating", "-role_1_gg_rating", "-role_23_gg_rating", "-role_24_gg_rating", "-role_25_gg_rating", "-role_26_gg_rating", "-role_27_gg_rating", "-role_2_gg_rating", "-role_37_gg_rating", "-role_38_gg_rating", "-role_39_gg_rating", "-role_3_gg_rating", "-role_40_gg_rating", "-role_45_gg_rating", "-role_46_gg_rating", "-role_47_gg_rating", "-role_48_gg_rating", "-role_49_gg_rating", "-role_4_gg_rating", "-role_50_gg_rating", "-role_51_gg_rating", "-role_52_gg_rating", "-role_53_gg_rating", "-role_54_gg_rating", "-role_55_gg_rating", "-role_56_gg_rating", "-role_57_gg_rating", "-role_58_gg_rating", "-role_5_gg_rating", "-role_63_gg_rating", "-role_64_gg_rating", "-role_65_gg_rating", "-role_66_gg_rating", "-role_6_gg_rating", "-role_71_gg_rating", "-role_72_gg_rating", "-role_74_gg_rating", "-role_75_gg_rating", "-role_7_gg_rating", "-role_8_gg_rating", "-role_9_gg_rating", "-total_face_stats", "-total_igs", "attribute_acceleration", "attribute_aggression", "attribute_agility", "attribute_balance", "attribute_ball_control", "attribute_composure", "attribute_crossing", "attribute_curve", "attribute_defensive_awareness", "attribute_dribbling", "attribute_finishing", "attribute_fk_accuracy", "attribute_gk_diving", "attribute_gk_handling", "attribute_gk_kicking", "attribute_gk_positioning", "attribute_gk_reflexes", "attribute_heading_accuracy", "attribute_interceptions", "attribute_jumping", "attribute_long_passing", "attribute_long_shots", "attribute_penalties", "attribute_positioning", "attribute_reactions", "attribute_short_passing", "attribute_shot_power", "attribute_sliding_tackle", "attribute_sprint_speed", "attribute_stamina", "attribute_standing_tackle", "attribute_strength", "attribute_vision", "attribute_volleys", "created_at", "current_price", "face_defending", "face_dribbling", "face_pace", "face_passing", "face_physicality", "face_shooting", "gg_rating", "gk_face_diving", "gk_face_handling", "gk_face_kicking", "gk_face_positioning", "gk_face_reflexes", "gk_face_speed", "grading_score", "number_of_all_playstyles", "number_of_playstyles", "number_of_playstyles_plus", "overall", "pc_current_price", "pos_0_gg_rating", "pos_10_gg_rating", "pos_12_gg_rating", "pos_14_gg_rating", "pos_16_gg_rating", "pos_18_gg_rating", "pos_23_gg_rating", "pos_25_gg_rating", "pos_27_gg_rating", "pos_3_gg_rating", "pos_5_gg_rating", "pos_7_gg_rating", "role_10_gg_rating", "role_11_gg_rating", "role_12_gg_rating", "role_13_gg_rating", "role_14_gg_rating", "role_15_gg_rating", "role_16_gg_rating", "role_17_gg_rating", "role_1_gg_rating", "role_23_gg_rating", "role_24_gg_rating", "role_25_gg_rating", "role_26_gg_rating", "role_27_gg_rating", "role_2_gg_rating", "role_37_gg_rating", "role_38_gg_rating", "role_39_gg_rating", "role_3_gg_rating", "role_40_gg_rating", "role_45_gg_rating", "role_46_gg_rating", "role_47_gg_rating", "role_48_gg_rating", "role_49_gg_rating", "role_4_gg_rating", "role_50_gg_rating", "role_51_gg_rating", "role_52_gg_rating", "role_53_gg_rating", "role_54_gg_rating", "role_55_gg_rating", "role_56_gg_rating", "role_57_gg_rating", "role_58_gg_rating", "role_5_gg_rating", "role_63_gg_rating", "role_64_gg_rating", "role_65_gg_rating", "role_66_gg_rating", "role_6_gg_rating", "role_71_gg_rating", "role_72_gg_rating", "role_74_gg_rating", "role_75_gg_rating", "role_7_gg_rating", "role_8_gg_rating", "role_9_gg_rating", "total_face_stats", "total_igs"], "in": "query", "name": "sorts", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-price-index": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-price-index", "method": "GET", "params": [], "path": "/futgg/fc27/price-index", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-price-range-changes": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-price-range-changes", "method": "GET", "params": [{"description": "Market platform; omission uses the native Console default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Only items extinct before the update; omit for all updates", "enum": ["yes"], "in": "query", "name": "extinct", "type": "string"}, {"description": "Positive safe integer from nextCursor, at most9007199254740991", "in": "query", "name": "before", "type": "integer"}], "path": "/futgg/fc27/price-range-changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"enum": ["yes"], "in": "query", "name": "extinct", "type": "string"}, {"in": "query", "name": "before", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-prices": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-prices", "method": "GET", "params": [{"default": "player-prices-ps5-dyn", "description": "Native publication key; ps5 is the website's Console dataset", "enum": ["player-prices-ps5", "player-prices-pc", "player-prices-ps5-dyn", "player-prices-pc-dyn"], "in": "query", "name": "dataset", "type": "string"}], "path": "/futgg/fc27/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["player-prices-ps5", "player-prices-pc", "player-prices-ps5-dyn", "player-prices-pc-dyn"], "in": "query", "name": "dataset", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-recent-changes": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-recent-changes", "method": "GET", "params": [{"description": "One-based page, default 1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/futgg/fc27/recent-changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-rush": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-rush", "method": "GET", "params": [], "path": "/futgg/fc27/rush", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-categories": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-categories", "method": "GET", "params": [], "path": "/futgg/fc27/sbc/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set", "method": "GET", "params": [{"description": "Native FC27 slug from listing, for example27-125-riccardo-calafiori", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/sbc/sets/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set-by-challenge": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set-by-challenge", "method": "GET", "params": [{"description": "Positive EA challenge ID from a native set", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/sbc/sets/by-challenge/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set-by-ea": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set-by-ea", "method": "GET", "params": [{"description": "Positive EA set ID from set eaId", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/sbc/sets/by-ea/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-sets": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-sets", "method": "GET", "params": [{"description": "One-based native page; default1; ignored in full-list mode", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native integer page size; nonpositive uses source default24; ignored in full-list mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native category from discovery", "enum": ["players", "upgrades", "challenges", "foundations"], "in": "query", "name": "category_slug", "type": "string"}, {"description": "Native SBC search text, up to1024bytes", "in": "query", "name": "search", "type": "string"}, {"description": "Native expired-only selector; explicit false preserved", "in": "query", "name": "expired_only", "type": "boolean"}, {"description": "Native expiring-soon selector; expired_only=true takes source precedence", "in": "query", "name": "expiring_soon", "type": "boolean"}, {"description": "Native full-list mode; source returns data without page fields", "in": "query", "name": "no_pagination", "type": "boolean"}], "path": "/futgg/fc27/sbc/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["players", "upgrades", "challenges", "foundations"], "in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "expired_only", "type": "boolean"}, {"in": "query", "name": "expiring_soon", "type": "boolean"}, {"in": "query", "name": "no_pagination", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-season-pass": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-season-pass", "method": "GET", "params": [], "path": "/futgg/fc27/season-pass", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-futgg-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function fc27_campaign_squads(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-campaign-squads", $params, $responseType);
    }
    public function fc27_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-catalog", $params, $responseType);
    }
    public function fc27_cheapest_by_rating(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-cheapest-by-rating", $params, $responseType);
    }
    public function fc27_cheapest_price_per_rating(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-cheapest-price-per-rating", $params, $responseType);
    }
    public function fc27_chemistry_style_roles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-chemistry-style-roles", $params, $responseType);
    }
    public function fc27_definitions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-definitions", $params, $responseType);
    }
    public function fc27_evolutions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-evolutions", $params, $responseType);
    }
    public function fc27_evolution(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-evolution", $params, $responseType);
    }
    public function fc27_gg_rating_ranks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-gg-rating-ranks", $params, $responseType);
    }
    public function fc27_gg_ratings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-gg-ratings", $params, $responseType);
    }
    public function fc27_manager_facets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-manager-facets", $params, $responseType);
    }
    public function fc27_manager_leagues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-manager-leagues", $params, $responseType);
    }
    public function fc27_managers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-managers", $params, $responseType);
    }
    public function fc27_manager(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-manager", $params, $responseType);
    }
    public function fc27_misc_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-misc-prices", $params, $responseType);
    }
    public function fc27_objective_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-objective-categories", $params, $responseType);
    }
    public function fc27_objective_groups(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-objective-groups", $params, $responseType);
    }
    public function fc27_objective_group_by_ea(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-objective-group-by-ea", $params, $responseType);
    }
    public function fc27_objective_group_by_objective(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-objective-group-by-objective", $params, $responseType);
    }
    public function fc27_objective_group(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-objective-group", $params, $responseType);
    }
    public function fc27_player_sorts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-player-sorts", $params, $responseType);
    }
    public function fc27_players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-players", $params, $responseType);
    }
    public function fc27_price_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-price-index", $params, $responseType);
    }
    public function fc27_price_range_changes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-price-range-changes", $params, $responseType);
    }
    public function fc27_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-prices", $params, $responseType);
    }
    public function fc27_recent_changes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-recent-changes", $params, $responseType);
    }
    public function fc27_rush(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-rush", $params, $responseType);
    }
    public function fc27_sbc_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-sbc-categories", $params, $responseType);
    }
    public function fc27_sbc_sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-sbc-sets", $params, $responseType);
    }
    public function fc27_sbc_set_by_challenge(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-sbc-set-by-challenge", $params, $responseType);
    }
    public function fc27_sbc_set_by_ea(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-sbc-set-by-ea", $params, $responseType);
    }
    public function fc27_sbc_set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-sbc-set", $params, $responseType);
    }
    public function fc27_season_pass(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("futgg-fc27-season-pass", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
