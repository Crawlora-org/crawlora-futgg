import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class FUTGGClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27CampaignSquads(params?: OperationParamsMap["futgg-fc27-campaign-squads"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Catalog(params?: OperationParamsMap["futgg-fc27-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27CheapestByRating(params?: OperationParamsMap["futgg-fc27-cheapest-by-rating"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27CheapestPricePerRating(params?: OperationParamsMap["futgg-fc27-cheapest-price-per-rating"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ChemistryStyleRoles(params?: OperationParamsMap["futgg-fc27-chemistry-style-roles"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Definitions(params: OperationParamsMap["futgg-fc27-definitions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Evolutions(params?: OperationParamsMap["futgg-fc27-evolutions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Evolution(params: OperationParamsMap["futgg-fc27-evolution"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27GgRatingRanks(params?: OperationParamsMap["futgg-fc27-gg-rating-ranks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27GgRatings(params?: OperationParamsMap["futgg-fc27-gg-ratings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ManagerFacets(params?: OperationParamsMap["futgg-fc27-manager-facets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ManagerLeagues(params?: OperationParamsMap["futgg-fc27-manager-leagues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Managers(params?: OperationParamsMap["futgg-fc27-managers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Manager(params: OperationParamsMap["futgg-fc27-manager"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27MiscPrices(params: OperationParamsMap["futgg-fc27-misc-prices"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ObjectiveCategories(params?: OperationParamsMap["futgg-fc27-objective-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ObjectiveGroups(params?: OperationParamsMap["futgg-fc27-objective-groups"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ObjectiveGroupByEa(params: OperationParamsMap["futgg-fc27-objective-group-by-ea"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ObjectiveGroupByObjective(params: OperationParamsMap["futgg-fc27-objective-group-by-objective"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27ObjectiveGroup(params: OperationParamsMap["futgg-fc27-objective-group"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27PlayerSorts(params?: OperationParamsMap["futgg-fc27-player-sorts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Players(params?: OperationParamsMap["futgg-fc27-players"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27PriceIndex(params?: OperationParamsMap["futgg-fc27-price-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27PriceRangeChanges(params?: OperationParamsMap["futgg-fc27-price-range-changes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Prices(params?: OperationParamsMap["futgg-fc27-prices"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27RecentChanges(params?: OperationParamsMap["futgg-fc27-recent-changes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27Rush(params?: OperationParamsMap["futgg-fc27-rush"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SbcCategories(params?: OperationParamsMap["futgg-fc27-sbc-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SbcSets(params?: OperationParamsMap["futgg-fc27-sbc-sets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SbcSetByChallenge(params: OperationParamsMap["futgg-fc27-sbc-set-by-challenge"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SbcSetByEa(params: OperationParamsMap["futgg-fc27-sbc-set-by-ea"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SbcSet(params: OperationParamsMap["futgg-fc27-sbc-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fc27SeasonPass(params?: OperationParamsMap["futgg-fc27-season-pass"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27CampaignSquads(params?: OperationParamsMap["futgg-fc27-campaign-squads"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Catalog(params?: OperationParamsMap["futgg-fc27-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27CheapestByRating(params?: OperationParamsMap["futgg-fc27-cheapest-by-rating"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27CheapestPricePerRating(params?: OperationParamsMap["futgg-fc27-cheapest-price-per-rating"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ChemistryStyleRoles(params?: OperationParamsMap["futgg-fc27-chemistry-style-roles"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Definitions(params: OperationParamsMap["futgg-fc27-definitions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Evolutions(params?: OperationParamsMap["futgg-fc27-evolutions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Evolution(params: OperationParamsMap["futgg-fc27-evolution"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27GgRatingRanks(params?: OperationParamsMap["futgg-fc27-gg-rating-ranks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27GgRatings(params?: OperationParamsMap["futgg-fc27-gg-ratings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ManagerFacets(params?: OperationParamsMap["futgg-fc27-manager-facets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ManagerLeagues(params?: OperationParamsMap["futgg-fc27-manager-leagues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Managers(params?: OperationParamsMap["futgg-fc27-managers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Manager(params: OperationParamsMap["futgg-fc27-manager"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27MiscPrices(params: OperationParamsMap["futgg-fc27-misc-prices"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ObjectiveCategories(params?: OperationParamsMap["futgg-fc27-objective-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ObjectiveGroups(params?: OperationParamsMap["futgg-fc27-objective-groups"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ObjectiveGroupByEa(params: OperationParamsMap["futgg-fc27-objective-group-by-ea"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ObjectiveGroupByObjective(params: OperationParamsMap["futgg-fc27-objective-group-by-objective"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27ObjectiveGroup(params: OperationParamsMap["futgg-fc27-objective-group"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27PlayerSorts(params?: OperationParamsMap["futgg-fc27-player-sorts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Players(params?: OperationParamsMap["futgg-fc27-players"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27PriceIndex(params?: OperationParamsMap["futgg-fc27-price-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27PriceRangeChanges(params?: OperationParamsMap["futgg-fc27-price-range-changes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Prices(params?: OperationParamsMap["futgg-fc27-prices"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27RecentChanges(params?: OperationParamsMap["futgg-fc27-recent-changes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27Rush(params?: OperationParamsMap["futgg-fc27-rush"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SbcCategories(params?: OperationParamsMap["futgg-fc27-sbc-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SbcSets(params?: OperationParamsMap["futgg-fc27-sbc-sets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SbcSetByChallenge(params: OperationParamsMap["futgg-fc27-sbc-set-by-challenge"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SbcSetByEa(params: OperationParamsMap["futgg-fc27-sbc-set-by-ea"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SbcSet(params: OperationParamsMap["futgg-fc27-sbc-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fc27SeasonPass(params?: OperationParamsMap["futgg-fc27-season-pass"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  fc27CampaignSquads(...args: OperationRequestArgs<"futgg-fc27-campaign-squads">): Promise<OperationResponseMap["futgg-fc27-campaign-squads"]>;
  fc27Catalog(...args: OperationRequestArgs<"futgg-fc27-catalog">): Promise<OperationResponseMap["futgg-fc27-catalog"]>;
  fc27CheapestByRating(...args: OperationRequestArgs<"futgg-fc27-cheapest-by-rating">): Promise<OperationResponseMap["futgg-fc27-cheapest-by-rating"]>;
  fc27CheapestPricePerRating(...args: OperationRequestArgs<"futgg-fc27-cheapest-price-per-rating">): Promise<OperationResponseMap["futgg-fc27-cheapest-price-per-rating"]>;
  fc27ChemistryStyleRoles(...args: OperationRequestArgs<"futgg-fc27-chemistry-style-roles">): Promise<OperationResponseMap["futgg-fc27-chemistry-style-roles"]>;
  fc27Definitions(...args: OperationRequestArgs<"futgg-fc27-definitions">): Promise<OperationResponseMap["futgg-fc27-definitions"]>;
  fc27Evolutions(...args: OperationRequestArgs<"futgg-fc27-evolutions">): Promise<OperationResponseMap["futgg-fc27-evolutions"]>;
  fc27Evolution(...args: OperationRequestArgs<"futgg-fc27-evolution">): Promise<OperationResponseMap["futgg-fc27-evolution"]>;
  fc27GgRatingRanks(...args: OperationRequestArgs<"futgg-fc27-gg-rating-ranks">): Promise<OperationResponseMap["futgg-fc27-gg-rating-ranks"]>;
  fc27GgRatings(...args: OperationRequestArgs<"futgg-fc27-gg-ratings">): Promise<OperationResponseMap["futgg-fc27-gg-ratings"]>;
  fc27ManagerFacets(...args: OperationRequestArgs<"futgg-fc27-manager-facets">): Promise<OperationResponseMap["futgg-fc27-manager-facets"]>;
  fc27ManagerLeagues(...args: OperationRequestArgs<"futgg-fc27-manager-leagues">): Promise<OperationResponseMap["futgg-fc27-manager-leagues"]>;
  fc27Managers(...args: OperationRequestArgs<"futgg-fc27-managers">): Promise<OperationResponseMap["futgg-fc27-managers"]>;
  fc27Manager(...args: OperationRequestArgs<"futgg-fc27-manager">): Promise<OperationResponseMap["futgg-fc27-manager"]>;
  fc27MiscPrices(...args: OperationRequestArgs<"futgg-fc27-misc-prices">): Promise<OperationResponseMap["futgg-fc27-misc-prices"]>;
  fc27ObjectiveCategories(...args: OperationRequestArgs<"futgg-fc27-objective-categories">): Promise<OperationResponseMap["futgg-fc27-objective-categories"]>;
  fc27ObjectiveGroups(...args: OperationRequestArgs<"futgg-fc27-objective-groups">): Promise<OperationResponseMap["futgg-fc27-objective-groups"]>;
  fc27ObjectiveGroupByEa(...args: OperationRequestArgs<"futgg-fc27-objective-group-by-ea">): Promise<OperationResponseMap["futgg-fc27-objective-group-by-ea"]>;
  fc27ObjectiveGroupByObjective(...args: OperationRequestArgs<"futgg-fc27-objective-group-by-objective">): Promise<OperationResponseMap["futgg-fc27-objective-group-by-objective"]>;
  fc27ObjectiveGroup(...args: OperationRequestArgs<"futgg-fc27-objective-group">): Promise<OperationResponseMap["futgg-fc27-objective-group"]>;
  fc27PlayerSorts(...args: OperationRequestArgs<"futgg-fc27-player-sorts">): Promise<OperationResponseMap["futgg-fc27-player-sorts"]>;
  fc27Players(...args: OperationRequestArgs<"futgg-fc27-players">): Promise<OperationResponseMap["futgg-fc27-players"]>;
  fc27PriceIndex(...args: OperationRequestArgs<"futgg-fc27-price-index">): Promise<OperationResponseMap["futgg-fc27-price-index"]>;
  fc27PriceRangeChanges(...args: OperationRequestArgs<"futgg-fc27-price-range-changes">): Promise<OperationResponseMap["futgg-fc27-price-range-changes"]>;
  fc27Prices(...args: OperationRequestArgs<"futgg-fc27-prices">): Promise<OperationResponseMap["futgg-fc27-prices"]>;
  fc27RecentChanges(...args: OperationRequestArgs<"futgg-fc27-recent-changes">): Promise<OperationResponseMap["futgg-fc27-recent-changes"]>;
  fc27Rush(...args: OperationRequestArgs<"futgg-fc27-rush">): Promise<OperationResponseMap["futgg-fc27-rush"]>;
  fc27SbcCategories(...args: OperationRequestArgs<"futgg-fc27-sbc-categories">): Promise<OperationResponseMap["futgg-fc27-sbc-categories"]>;
  fc27SbcSets(...args: OperationRequestArgs<"futgg-fc27-sbc-sets">): Promise<OperationResponseMap["futgg-fc27-sbc-sets"]>;
  fc27SbcSetByChallenge(...args: OperationRequestArgs<"futgg-fc27-sbc-set-by-challenge">): Promise<OperationResponseMap["futgg-fc27-sbc-set-by-challenge"]>;
  fc27SbcSetByEa(...args: OperationRequestArgs<"futgg-fc27-sbc-set-by-ea">): Promise<OperationResponseMap["futgg-fc27-sbc-set-by-ea"]>;
  fc27SbcSet(...args: OperationRequestArgs<"futgg-fc27-sbc-set">): Promise<OperationResponseMap["futgg-fc27-sbc-set"]>;
  fc27SeasonPass(...args: OperationRequestArgs<"futgg-fc27-season-pass">): Promise<OperationResponseMap["futgg-fc27-season-pass"]>;
}
export { FUTGGClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default FUTGGClient;
