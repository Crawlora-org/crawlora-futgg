require "json"
require "net/http"
require "uri"

module Crawlora
  module Futgg
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"futgg-fc27-campaign-squads": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-campaign-squads", "method": "GET", "params": [], "path": "/futgg/fc27/campaign-squads", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-catalog": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-catalog", "method": "GET", "params": [], "path": "/futgg/fc27/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-cheapest-by-rating": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-cheapest-by-rating", "method": "GET", "params": [{"description": "Market platform; omission uses the native Console default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Nation eaId from the catalog", "in": "query", "name": "nation_id", "type": "integer"}, {"description": "League eaId from the catalog", "in": "query", "name": "league_id", "type": "integer"}, {"description": "Native grouped-club eaId from the catalog", "in": "query", "name": "club_id", "type": "integer"}, {"description": "Rarity eaId from the catalog", "in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values from campaign-squads; CSV OR selection, distinct from rarity/player EA IDs", "in": "query", "items": {"type": "integer"}, "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values to exclude; CSV selection", "in": "query", "items": {"type": "integer"}, "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated primary/alternative positions:0,3,5,7,10,12,14,16,18,23,25,27; OR within selection", "in": "query", "items": {"enum": [0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27], "type": "integer"}, "name": "positions", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated strong-foot codes:1 right,2 left; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native gender codes:1 male,2 female; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "gender", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native body-type codes:1,2,3,4,5,6,7,8,9,10; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "type": "integer"}, "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated possible chemistry-style codes:1 explosive,2 lengthy,3 controlled; OR within selection", "in": "query", "items": {"enum": [1, 2, 3], "type": "integer"}, "name": "accelerate_types", "type": "array"}, {"description": "Native player name search text, up to 1024 bytes", "in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native types:1 Regular (holographic),2 Pristine; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "holographic_type", "type": "array"}, {"description": "Omit for native Hide mode; true includes holographics,only restricts to holographics", "enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"description": "Native inclusive lower bound: Min OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__lte", "type": "integer"}], "path": "/futgg/fc27/cheapest-by-rating", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"in": "query", "name": "nation_id", "type": "integer"}, {"in": "query", "name": "league_id", "type": "integer"}, {"in": "query", "name": "club_id", "type": "integer"}, {"in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "in": "query", "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "enum": ["0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"], "in": "query", "name": "positions", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "gender", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], "in": "query", "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3"], "in": "query", "name": "accelerate_types", "type": "array"}, {"in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "holographic_type", "type": "array"}, {"enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"in": "query", "name": "overall__gte", "type": "integer"}, {"in": "query", "name": "overall__lte", "type": "integer"}, {"in": "query", "name": "grading_score__gte", "type": "integer"}, {"in": "query", "name": "grading_score__lte", "type": "integer"}, {"in": "query", "name": "price__gte", "type": "integer"}, {"in": "query", "name": "price__lte", "type": "integer"}, {"in": "query", "name": "number_of_positions__gte", "type": "integer"}, {"in": "query", "name": "number_of_positions__lte", "type": "integer"}, {"in": "query", "name": "playstyles_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_count__lte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__lte", "type": "integer"}, {"in": "query", "name": "pc_price__gte", "type": "integer"}, {"in": "query", "name": "pc_price__lte", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-cheapest-price-per-rating": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-cheapest-price-per-rating", "method": "GET", "params": [], "path": "/futgg/fc27/cheapest-price-per-rating", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-chemistry-style-roles": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-chemistry-style-roles", "method": "GET", "params": [], "path": "/futgg/fc27/chemistry-style-roles", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-definitions": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-definitions", "method": "GET", "params": [{"description": "Comma-separated EA item IDs, 1 to 100", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/futgg/fc27/definitions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-evolution": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-evolution", "method": "GET", "params": [{"description": "Native evolution slug from listing; numeric prefix is the site evolution ID, not EA ID", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/evolutions/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-evolutions": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-evolutions", "method": "GET", "params": [{"description": "One-based source page; omission resolves native page1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native integer size; nonpositive uses source default30; ignored in full mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native evolution name search, up to1024bytes", "in": "query", "name": "name", "type": "string"}, {"description": "Native expired-list selector; explicit false preserved", "in": "query", "name": "only_expired", "type": "boolean"}, {"description": "Native option that widens source cosmetic coverage; not an exclusive type predicate", "in": "query", "name": "include_cosmetics", "type": "boolean"}, {"description": "Return source data-only full-list mode; ignores paging controls", "in": "query", "name": "no_pagination", "type": "boolean"}], "path": "/futgg/fc27/evolutions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "only_expired", "type": "boolean"}, {"in": "query", "name": "include_cosmetics", "type": "boolean"}, {"in": "query", "name": "no_pagination", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-gg-rating-ranks": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-gg-rating-ranks", "method": "GET", "params": [], "path": "/futgg/fc27/gg-rating-ranks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-gg-ratings": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-gg-ratings", "method": "GET", "params": [], "path": "/futgg/fc27/gg-ratings", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager", "method": "GET", "params": [{"description": "Native manager ID from the manager list; distinct from nation/league selectors", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/managers/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager-facets": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager-facets", "method": "GET", "params": [], "path": "/futgg/fc27/manager-facets", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-manager-leagues": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-manager-leagues", "method": "GET", "params": [], "path": "/futgg/fc27/manager-leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-managers": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-managers", "method": "GET", "params": [{"description": "Native platform; omission uses the source default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Native card quality; all is a no-filter sentinel", "enum": ["all", "bronze", "silver", "gold"], "in": "query", "name": "quality", "type": "string"}, {"description": "Native price-listing selector", "enum": ["all", "only", "hide"], "in": "query", "name": "extinct", "type": "string"}, {"description": "Native name search, at most100characters", "in": "query", "name": "q", "type": "string"}, {"description": "queryValue from manager facet nations", "in": "query", "name": "nation", "type": "integer"}, {"description": "queryValue from manager facet leagues;0is unresolved", "in": "query", "name": "league", "type": "integer"}, {"description": "Native inclusive minimum;0is explicit and affects unpriced records", "in": "query", "name": "min_price", "type": "integer"}, {"description": "Native inclusive maximum", "in": "query", "name": "max_price", "type": "integer"}, {"description": "Positive native page; out-of-range pages retain404", "in": "query", "name": "page", "type": "integer"}, {"description": "Native page size1through96", "in": "query", "name": "page_size", "type": "integer"}], "path": "/futgg/fc27/managers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"enum": ["all", "bronze", "silver", "gold"], "in": "query", "name": "quality", "type": "string"}, {"enum": ["all", "only", "hide"], "in": "query", "name": "extinct", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "nation", "type": "integer"}, {"in": "query", "name": "league", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-misc-prices": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-misc-prices", "method": "GET", "params": [{"description": "Native publication platform", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "required": true, "type": "string"}], "path": "/futgg/fc27/misc-prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-categories": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-categories", "method": "GET", "params": [], "path": "/futgg/fc27/objective-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group", "method": "GET", "params": [{"description": "Native objective group slug from listing", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/objectives/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group-by-ea": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group-by-ea", "method": "GET", "params": [{"description": "Positive EA group ID from listing eaId", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/objectives/by-ea/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-group-by-objective": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-group-by-objective", "method": "GET", "params": [{"description": "Positive child EA objective ID", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/objectives/by-objective/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-objective-groups": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-objective-groups", "method": "GET", "params": [{"description": "Native one-based page, default1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native size; nonpositive resolves default30; ignored in full mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native group category", "enum": ["coming-soon", "foundations", "seasonal", "campaigns", "live-events", "milestones", "mastery", "fc-pro"], "in": "query", "name": "category_slug", "type": "string"}, {"description": "Return native complete data-only envelope", "in": "query", "name": "no_pagination", "type": "boolean"}, {"description": "Native flag; omission and explicit presence differ as described", "in": "query", "name": "hide_expired", "type": "boolean"}, {"description": "Include source-published taskless preview metadata", "in": "query", "name": "include_unreleased", "type": "boolean"}], "path": "/futgg/fc27/objectives", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["coming-soon", "foundations", "seasonal", "campaigns", "live-events", "milestones", "mastery", "fc-pro"], "in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "no_pagination", "type": "boolean"}, {"in": "query", "name": "hide_expired", "type": "boolean"}, {"in": "query", "name": "include_unreleased", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-player-sorts": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-player-sorts", "method": "GET", "params": [{"default": "console", "description": "Native UI price-platform context", "enum": ["console", "pc"], "in": "query", "name": "platform", "type": "string"}], "path": "/futgg/fc27/player-sorts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["console", "pc"], "in": "query", "name": "platform", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-players": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-players", "method": "GET", "params": [{"description": "Nation eaId from the catalog", "in": "query", "name": "nation_id", "type": "integer"}, {"description": "League eaId from the catalog", "in": "query", "name": "league_id", "type": "integer"}, {"description": "Native grouped-club eaId from the catalog", "in": "query", "name": "club_id", "type": "integer"}, {"description": "Rarity eaId from the catalog", "in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values from campaign-squads; CSV OR selection, distinct from rarity/player EA IDs", "in": "query", "items": {"type": "integer"}, "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Native campaign-squad id values to exclude; CSV selection", "in": "query", "items": {"type": "integer"}, "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated primary/alternative positions:0,3,5,7,10,12,14,16,18,23,25,27; OR within selection", "in": "query", "items": {"enum": [0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27], "type": "integer"}, "name": "positions", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated strong-foot codes:1 right,2 left; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native gender codes:1 male,2 female; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "gender", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native body-type codes:1,2,3,4,5,6,7,8,9,10; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "type": "integer"}, "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated possible chemistry-style codes:1 explosive,2 lengthy,3 controlled; OR within selection", "in": "query", "items": {"enum": [1, 2, 3], "type": "integer"}, "name": "accelerate_types", "type": "array"}, {"description": "Native player name search text, up to 1024 bytes", "in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated exact star selections:1,2,3,4,5; OR within selection", "in": "query", "items": {"enum": [1, 2, 3, 4, 5], "type": "integer"}, "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated native types:1 Regular (holographic),2 Pristine; OR within selection", "in": "query", "items": {"enum": [1, 2], "type": "integer"}, "name": "holographic_type", "type": "array"}, {"description": "Omit for native Hide mode; true includes holographics,only restricts to holographics", "enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"description": "Native inclusive lower bound: Min OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max OVR (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "overall__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Item Score (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "grading_score__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "price__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Positions (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "number_of_positions__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max PlayStyles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "playstyles_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles+ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Roles++ (console); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "role_plus_plus_count__lte", "type": "integer"}, {"description": "Native inclusive lower bound: Min Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__gte", "type": "integer"}, {"description": "Native inclusive upper bound: Max Price (pc); zero is forwarded unchanged", "in": "query", "minimum": 0, "name": "pc_price__lte", "type": "integer"}, {"default": 1, "description": "Native one-based page", "in": "query", "name": "page", "type": "integer"}, {"default": 3, "description": "API result count bound, 1 to 100", "in": "query", "name": "count", "type": "integer"}, {"description": "Single native signed key from player-sorts discovery; omit for native GG-rating order", "enum": ["-attribute_acceleration", "-attribute_aggression", "-attribute_agility", "-attribute_balance", "-attribute_ball_control", "-attribute_composure", "-attribute_crossing", "-attribute_curve", "-attribute_defensive_awareness", "-attribute_dribbling", "-attribute_finishing", "-attribute_fk_accuracy", "-attribute_gk_diving", "-attribute_gk_handling", "-attribute_gk_kicking", "-attribute_gk_positioning", "-attribute_gk_reflexes", "-attribute_heading_accuracy", "-attribute_interceptions", "-attribute_jumping", "-attribute_long_passing", "-attribute_long_shots", "-attribute_penalties", "-attribute_positioning", "-attribute_reactions", "-attribute_short_passing", "-attribute_shot_power", "-attribute_sliding_tackle", "-attribute_sprint_speed", "-attribute_stamina", "-attribute_standing_tackle", "-attribute_strength", "-attribute_vision", "-attribute_volleys", "-created_at", "-current_price", "-face_defending", "-face_dribbling", "-face_pace", "-face_passing", "-face_physicality", "-face_shooting", "-gg_rating", "-gk_face_diving", "-gk_face_handling", "-gk_face_kicking", "-gk_face_positioning", "-gk_face_reflexes", "-gk_face_speed", "-grading_score", "-number_of_all_playstyles", "-number_of_playstyles", "-number_of_playstyles_plus", "-overall", "-pc_current_price", "-pos_0_gg_rating", "-pos_10_gg_rating", "-pos_12_gg_rating", "-pos_14_gg_rating", "-pos_16_gg_rating", "-pos_18_gg_rating", "-pos_23_gg_rating", "-pos_25_gg_rating", "-pos_27_gg_rating", "-pos_3_gg_rating", "-pos_5_gg_rating", "-pos_7_gg_rating", "-role_10_gg_rating", "-role_11_gg_rating", "-role_12_gg_rating", "-role_13_gg_rating", "-role_14_gg_rating", "-role_15_gg_rating", "-role_16_gg_rating", "-role_17_gg_rating", "-role_1_gg_rating", "-role_23_gg_rating", "-role_24_gg_rating", "-role_25_gg_rating", "-role_26_gg_rating", "-role_27_gg_rating", "-role_2_gg_rating", "-role_37_gg_rating", "-role_38_gg_rating", "-role_39_gg_rating", "-role_3_gg_rating", "-role_40_gg_rating", "-role_45_gg_rating", "-role_46_gg_rating", "-role_47_gg_rating", "-role_48_gg_rating", "-role_49_gg_rating", "-role_4_gg_rating", "-role_50_gg_rating", "-role_51_gg_rating", "-role_52_gg_rating", "-role_53_gg_rating", "-role_54_gg_rating", "-role_55_gg_rating", "-role_56_gg_rating", "-role_57_gg_rating", "-role_58_gg_rating", "-role_5_gg_rating", "-role_63_gg_rating", "-role_64_gg_rating", "-role_65_gg_rating", "-role_66_gg_rating", "-role_6_gg_rating", "-role_71_gg_rating", "-role_72_gg_rating", "-role_74_gg_rating", "-role_75_gg_rating", "-role_7_gg_rating", "-role_8_gg_rating", "-role_9_gg_rating", "-total_face_stats", "-total_igs", "attribute_acceleration", "attribute_aggression", "attribute_agility", "attribute_balance", "attribute_ball_control", "attribute_composure", "attribute_crossing", "attribute_curve", "attribute_defensive_awareness", "attribute_dribbling", "attribute_finishing", "attribute_fk_accuracy", "attribute_gk_diving", "attribute_gk_handling", "attribute_gk_kicking", "attribute_gk_positioning", "attribute_gk_reflexes", "attribute_heading_accuracy", "attribute_interceptions", "attribute_jumping", "attribute_long_passing", "attribute_long_shots", "attribute_penalties", "attribute_positioning", "attribute_reactions", "attribute_short_passing", "attribute_shot_power", "attribute_sliding_tackle", "attribute_sprint_speed", "attribute_stamina", "attribute_standing_tackle", "attribute_strength", "attribute_vision", "attribute_volleys", "created_at", "current_price", "face_defending", "face_dribbling", "face_pace", "face_passing", "face_physicality", "face_shooting", "gg_rating", "gk_face_diving", "gk_face_handling", "gk_face_kicking", "gk_face_positioning", "gk_face_reflexes", "gk_face_speed", "grading_score", "number_of_all_playstyles", "number_of_playstyles", "number_of_playstyles_plus", "overall", "pc_current_price", "pos_0_gg_rating", "pos_10_gg_rating", "pos_12_gg_rating", "pos_14_gg_rating", "pos_16_gg_rating", "pos_18_gg_rating", "pos_23_gg_rating", "pos_25_gg_rating", "pos_27_gg_rating", "pos_3_gg_rating", "pos_5_gg_rating", "pos_7_gg_rating", "role_10_gg_rating", "role_11_gg_rating", "role_12_gg_rating", "role_13_gg_rating", "role_14_gg_rating", "role_15_gg_rating", "role_16_gg_rating", "role_17_gg_rating", "role_1_gg_rating", "role_23_gg_rating", "role_24_gg_rating", "role_25_gg_rating", "role_26_gg_rating", "role_27_gg_rating", "role_2_gg_rating", "role_37_gg_rating", "role_38_gg_rating", "role_39_gg_rating", "role_3_gg_rating", "role_40_gg_rating", "role_45_gg_rating", "role_46_gg_rating", "role_47_gg_rating", "role_48_gg_rating", "role_49_gg_rating", "role_4_gg_rating", "role_50_gg_rating", "role_51_gg_rating", "role_52_gg_rating", "role_53_gg_rating", "role_54_gg_rating", "role_55_gg_rating", "role_56_gg_rating", "role_57_gg_rating", "role_58_gg_rating", "role_5_gg_rating", "role_63_gg_rating", "role_64_gg_rating", "role_65_gg_rating", "role_66_gg_rating", "role_6_gg_rating", "role_71_gg_rating", "role_72_gg_rating", "role_74_gg_rating", "role_75_gg_rating", "role_7_gg_rating", "role_8_gg_rating", "role_9_gg_rating", "total_face_stats", "total_igs"], "in": "query", "name": "sorts", "type": "string"}], "path": "/futgg/fc27/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "nation_id", "type": "integer"}, {"in": "query", "name": "league_id", "type": "integer"}, {"in": "query", "name": "club_id", "type": "integer"}, {"in": "query", "name": "rarity_id", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "in": "query", "name": "excluded_rarity_squad_id", "type": "array"}, {"collectionFormat": "csv", "enum": ["0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"], "in": "query", "name": "positions", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "gender", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], "in": "query", "name": "body_types", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3"], "in": "query", "name": "accelerate_types", "type": "array"}, {"in": "query", "name": "name", "type": "string"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "skill_moves", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "weak_foot", "type": "array"}, {"collectionFormat": "csv", "enum": ["1", "2"], "in": "query", "name": "holographic_type", "type": "array"}, {"enum": ["true", "only"], "in": "query", "name": "show_holographics", "type": "string"}, {"in": "query", "name": "overall__gte", "type": "integer"}, {"in": "query", "name": "overall__lte", "type": "integer"}, {"in": "query", "name": "grading_score__gte", "type": "integer"}, {"in": "query", "name": "grading_score__lte", "type": "integer"}, {"in": "query", "name": "price__gte", "type": "integer"}, {"in": "query", "name": "price__lte", "type": "integer"}, {"in": "query", "name": "number_of_positions__gte", "type": "integer"}, {"in": "query", "name": "number_of_positions__lte", "type": "integer"}, {"in": "query", "name": "playstyles_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_count__lte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__gte", "type": "integer"}, {"in": "query", "name": "playstyles_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_count__lte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__gte", "type": "integer"}, {"in": "query", "name": "role_plus_plus_count__lte", "type": "integer"}, {"in": "query", "name": "pc_price__gte", "type": "integer"}, {"in": "query", "name": "pc_price__lte", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["-attribute_acceleration", "-attribute_aggression", "-attribute_agility", "-attribute_balance", "-attribute_ball_control", "-attribute_composure", "-attribute_crossing", "-attribute_curve", "-attribute_defensive_awareness", "-attribute_dribbling", "-attribute_finishing", "-attribute_fk_accuracy", "-attribute_gk_diving", "-attribute_gk_handling", "-attribute_gk_kicking", "-attribute_gk_positioning", "-attribute_gk_reflexes", "-attribute_heading_accuracy", "-attribute_interceptions", "-attribute_jumping", "-attribute_long_passing", "-attribute_long_shots", "-attribute_penalties", "-attribute_positioning", "-attribute_reactions", "-attribute_short_passing", "-attribute_shot_power", "-attribute_sliding_tackle", "-attribute_sprint_speed", "-attribute_stamina", "-attribute_standing_tackle", "-attribute_strength", "-attribute_vision", "-attribute_volleys", "-created_at", "-current_price", "-face_defending", "-face_dribbling", "-face_pace", "-face_passing", "-face_physicality", "-face_shooting", "-gg_rating", "-gk_face_diving", "-gk_face_handling", "-gk_face_kicking", "-gk_face_positioning", "-gk_face_reflexes", "-gk_face_speed", "-grading_score", "-number_of_all_playstyles", "-number_of_playstyles", "-number_of_playstyles_plus", "-overall", "-pc_current_price", "-pos_0_gg_rating", "-pos_10_gg_rating", "-pos_12_gg_rating", "-pos_14_gg_rating", "-pos_16_gg_rating", "-pos_18_gg_rating", "-pos_23_gg_rating", "-pos_25_gg_rating", "-pos_27_gg_rating", "-pos_3_gg_rating", "-pos_5_gg_rating", "-pos_7_gg_rating", "-role_10_gg_rating", "-role_11_gg_rating", "-role_12_gg_rating", "-role_13_gg_rating", "-role_14_gg_rating", "-role_15_gg_rating", "-role_16_gg_rating", "-role_17_gg_rating", "-role_1_gg_rating", "-role_23_gg_rating", "-role_24_gg_rating", "-role_25_gg_rating", "-role_26_gg_rating", "-role_27_gg_rating", "-role_2_gg_rating", "-role_37_gg_rating", "-role_38_gg_rating", "-role_39_gg_rating", "-role_3_gg_rating", "-role_40_gg_rating", "-role_45_gg_rating", "-role_46_gg_rating", "-role_47_gg_rating", "-role_48_gg_rating", "-role_49_gg_rating", "-role_4_gg_rating", "-role_50_gg_rating", "-role_51_gg_rating", "-role_52_gg_rating", "-role_53_gg_rating", "-role_54_gg_rating", "-role_55_gg_rating", "-role_56_gg_rating", "-role_57_gg_rating", "-role_58_gg_rating", "-role_5_gg_rating", "-role_63_gg_rating", "-role_64_gg_rating", "-role_65_gg_rating", "-role_66_gg_rating", "-role_6_gg_rating", "-role_71_gg_rating", "-role_72_gg_rating", "-role_74_gg_rating", "-role_75_gg_rating", "-role_7_gg_rating", "-role_8_gg_rating", "-role_9_gg_rating", "-total_face_stats", "-total_igs", "attribute_acceleration", "attribute_aggression", "attribute_agility", "attribute_balance", "attribute_ball_control", "attribute_composure", "attribute_crossing", "attribute_curve", "attribute_defensive_awareness", "attribute_dribbling", "attribute_finishing", "attribute_fk_accuracy", "attribute_gk_diving", "attribute_gk_handling", "attribute_gk_kicking", "attribute_gk_positioning", "attribute_gk_reflexes", "attribute_heading_accuracy", "attribute_interceptions", "attribute_jumping", "attribute_long_passing", "attribute_long_shots", "attribute_penalties", "attribute_positioning", "attribute_reactions", "attribute_short_passing", "attribute_shot_power", "attribute_sliding_tackle", "attribute_sprint_speed", "attribute_stamina", "attribute_standing_tackle", "attribute_strength", "attribute_vision", "attribute_volleys", "created_at", "current_price", "face_defending", "face_dribbling", "face_pace", "face_passing", "face_physicality", "face_shooting", "gg_rating", "gk_face_diving", "gk_face_handling", "gk_face_kicking", "gk_face_positioning", "gk_face_reflexes", "gk_face_speed", "grading_score", "number_of_all_playstyles", "number_of_playstyles", "number_of_playstyles_plus", "overall", "pc_current_price", "pos_0_gg_rating", "pos_10_gg_rating", "pos_12_gg_rating", "pos_14_gg_rating", "pos_16_gg_rating", "pos_18_gg_rating", "pos_23_gg_rating", "pos_25_gg_rating", "pos_27_gg_rating", "pos_3_gg_rating", "pos_5_gg_rating", "pos_7_gg_rating", "role_10_gg_rating", "role_11_gg_rating", "role_12_gg_rating", "role_13_gg_rating", "role_14_gg_rating", "role_15_gg_rating", "role_16_gg_rating", "role_17_gg_rating", "role_1_gg_rating", "role_23_gg_rating", "role_24_gg_rating", "role_25_gg_rating", "role_26_gg_rating", "role_27_gg_rating", "role_2_gg_rating", "role_37_gg_rating", "role_38_gg_rating", "role_39_gg_rating", "role_3_gg_rating", "role_40_gg_rating", "role_45_gg_rating", "role_46_gg_rating", "role_47_gg_rating", "role_48_gg_rating", "role_49_gg_rating", "role_4_gg_rating", "role_50_gg_rating", "role_51_gg_rating", "role_52_gg_rating", "role_53_gg_rating", "role_54_gg_rating", "role_55_gg_rating", "role_56_gg_rating", "role_57_gg_rating", "role_58_gg_rating", "role_5_gg_rating", "role_63_gg_rating", "role_64_gg_rating", "role_65_gg_rating", "role_66_gg_rating", "role_6_gg_rating", "role_71_gg_rating", "role_72_gg_rating", "role_74_gg_rating", "role_75_gg_rating", "role_7_gg_rating", "role_8_gg_rating", "role_9_gg_rating", "total_face_stats", "total_igs"], "in": "query", "name": "sorts", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-price-index": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-price-index", "method": "GET", "params": [], "path": "/futgg/fc27/price-index", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-price-range-changes": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-price-range-changes", "method": "GET", "params": [{"description": "Market platform; omission uses the native Console default", "enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"description": "Only items extinct before the update; omit for all updates", "enum": ["yes"], "in": "query", "name": "extinct", "type": "string"}, {"description": "Positive safe integer from nextCursor, at most9007199254740991", "in": "query", "name": "before", "type": "integer"}], "path": "/futgg/fc27/price-range-changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ps5", "pc"], "in": "query", "name": "platform", "type": "string"}, {"enum": ["yes"], "in": "query", "name": "extinct", "type": "string"}, {"in": "query", "name": "before", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-prices": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-prices", "method": "GET", "params": [{"default": "player-prices-ps5-dyn", "description": "Native publication key; ps5 is the website's Console dataset", "enum": ["player-prices-ps5", "player-prices-pc", "player-prices-ps5-dyn", "player-prices-pc-dyn"], "in": "query", "name": "dataset", "type": "string"}], "path": "/futgg/fc27/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["player-prices-ps5", "player-prices-pc", "player-prices-ps5-dyn", "player-prices-pc-dyn"], "in": "query", "name": "dataset", "type": "string"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-recent-changes": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-recent-changes", "method": "GET", "params": [{"description": "One-based page, default 1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/futgg/fc27/recent-changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-rush": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-rush", "method": "GET", "params": [], "path": "/futgg/fc27/rush", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-categories": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-categories", "method": "GET", "params": [], "path": "/futgg/fc27/sbc/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set", "method": "GET", "params": [{"description": "Native FC27 slug from listing, for example27-125-riccardo-calafiori", "in": "path", "name": "slug", "required": true, "type": "string"}], "path": "/futgg/fc27/sbc/sets/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set-by-challenge": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set-by-challenge", "method": "GET", "params": [{"description": "Positive EA challenge ID from a native set", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/sbc/sets/by-challenge/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-set-by-ea": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-set-by-ea", "method": "GET", "params": [{"description": "Positive EA set ID from set eaId", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/futgg/fc27/sbc/sets/by-ea/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "futgg-fc27-sbc-sets": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-sbc-sets", "method": "GET", "params": [{"description": "One-based native page; default1; ignored in full-list mode", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Native integer page size; nonpositive uses source default24; ignored in full-list mode", "in": "query", "name": "page_size", "type": "integer"}, {"description": "Native category from discovery", "enum": ["players", "upgrades", "challenges", "foundations"], "in": "query", "name": "category_slug", "type": "string"}, {"description": "Native SBC search text, up to1024bytes", "in": "query", "name": "search", "type": "string"}, {"description": "Native expired-only selector; explicit false preserved", "in": "query", "name": "expired_only", "type": "boolean"}, {"description": "Native expiring-soon selector; expired_only=true takes source precedence", "in": "query", "name": "expiring_soon", "type": "boolean"}, {"description": "Native full-list mode; source returns data without page fields", "in": "query", "name": "no_pagination", "type": "boolean"}], "path": "/futgg/fc27/sbc/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["players", "upgrades", "challenges", "foundations"], "in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "expired_only", "type": "boolean"}, {"in": "query", "name": "expiring_soon", "type": "boolean"}, {"in": "query", "name": "no_pagination", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "futgg-fc27-season-pass": {"bodyParam": null, "bodyRequired": false, "id": "futgg-fc27-season-pass", "method": "GET", "params": [], "path": "/futgg/fc27/season-pass", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["futgg-fc27-campaign-squads", "futgg-fc27-catalog", "futgg-fc27-cheapest-by-rating", "futgg-fc27-cheapest-price-per-rating", "futgg-fc27-chemistry-style-roles", "futgg-fc27-definitions", "futgg-fc27-evolution", "futgg-fc27-evolutions", "futgg-fc27-gg-rating-ranks", "futgg-fc27-gg-ratings", "futgg-fc27-manager", "futgg-fc27-manager-facets", "futgg-fc27-manager-leagues", "futgg-fc27-managers", "futgg-fc27-misc-prices", "futgg-fc27-objective-categories", "futgg-fc27-objective-group", "futgg-fc27-objective-group-by-ea", "futgg-fc27-objective-group-by-objective", "futgg-fc27-objective-groups", "futgg-fc27-player-sorts", "futgg-fc27-players", "futgg-fc27-price-index", "futgg-fc27-price-range-changes", "futgg-fc27-prices", "futgg-fc27-recent-changes", "futgg-fc27-rush", "futgg-fc27-sbc-categories", "futgg-fc27-sbc-set", "futgg-fc27-sbc-set-by-challenge", "futgg-fc27-sbc-set-by-ea", "futgg-fc27-sbc-sets", "futgg-fc27-season-pass"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-futgg-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('fc27_campaign_squads') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-campaign-squads', params, response_type: response_type)
      end
      define_method('fc27_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-catalog', params, response_type: response_type)
      end
      define_method('fc27_cheapest_by_rating') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-cheapest-by-rating', params, response_type: response_type)
      end
      define_method('fc27_cheapest_price_per_rating') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-cheapest-price-per-rating', params, response_type: response_type)
      end
      define_method('fc27_chemistry_style_roles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-chemistry-style-roles', params, response_type: response_type)
      end
      define_method('fc27_definitions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-definitions', params, response_type: response_type)
      end
      define_method('fc27_evolutions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-evolutions', params, response_type: response_type)
      end
      define_method('fc27_evolution') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-evolution', params, response_type: response_type)
      end
      define_method('fc27_gg_rating_ranks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-gg-rating-ranks', params, response_type: response_type)
      end
      define_method('fc27_gg_ratings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-gg-ratings', params, response_type: response_type)
      end
      define_method('fc27_manager_facets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-manager-facets', params, response_type: response_type)
      end
      define_method('fc27_manager_leagues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-manager-leagues', params, response_type: response_type)
      end
      define_method('fc27_managers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-managers', params, response_type: response_type)
      end
      define_method('fc27_manager') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-manager', params, response_type: response_type)
      end
      define_method('fc27_misc_prices') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-misc-prices', params, response_type: response_type)
      end
      define_method('fc27_objective_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-objective-categories', params, response_type: response_type)
      end
      define_method('fc27_objective_groups') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-objective-groups', params, response_type: response_type)
      end
      define_method('fc27_objective_group_by_ea') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-objective-group-by-ea', params, response_type: response_type)
      end
      define_method('fc27_objective_group_by_objective') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-objective-group-by-objective', params, response_type: response_type)
      end
      define_method('fc27_objective_group') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-objective-group', params, response_type: response_type)
      end
      define_method('fc27_player_sorts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-player-sorts', params, response_type: response_type)
      end
      define_method('fc27_players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-players', params, response_type: response_type)
      end
      define_method('fc27_price_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-price-index', params, response_type: response_type)
      end
      define_method('fc27_price_range_changes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-price-range-changes', params, response_type: response_type)
      end
      define_method('fc27_prices') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-prices', params, response_type: response_type)
      end
      define_method('fc27_recent_changes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-recent-changes', params, response_type: response_type)
      end
      define_method('fc27_rush') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-rush', params, response_type: response_type)
      end
      define_method('fc27_sbc_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-sbc-categories', params, response_type: response_type)
      end
      define_method('fc27_sbc_sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-sbc-sets', params, response_type: response_type)
      end
      define_method('fc27_sbc_set_by_challenge') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-sbc-set-by-challenge', params, response_type: response_type)
      end
      define_method('fc27_sbc_set_by_ea') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-sbc-set-by-ea', params, response_type: response_type)
      end
      define_method('fc27_sbc_set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-sbc-set', params, response_type: response_type)
      end
      define_method('fc27_season_pass') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('futgg-fc27-season-pass', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
