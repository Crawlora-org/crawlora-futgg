import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FUTGGClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-futgg-js/0.1.0" });
    this["fc27CampaignSquads"] = (...args) => this.request("futgg-fc27-campaign-squads", ...args);
    this["fc27Catalog"] = (...args) => this.request("futgg-fc27-catalog", ...args);
    this["fc27CheapestByRating"] = (...args) => this.request("futgg-fc27-cheapest-by-rating", ...args);
    this["fc27CheapestPricePerRating"] = (...args) => this.request("futgg-fc27-cheapest-price-per-rating", ...args);
    this["fc27ChemistryStyleRoles"] = (...args) => this.request("futgg-fc27-chemistry-style-roles", ...args);
    this["fc27Definitions"] = (...args) => this.request("futgg-fc27-definitions", ...args);
    this["fc27Evolutions"] = (...args) => this.request("futgg-fc27-evolutions", ...args);
    this["fc27Evolution"] = (...args) => this.request("futgg-fc27-evolution", ...args);
    this["fc27GgRatingRanks"] = (...args) => this.request("futgg-fc27-gg-rating-ranks", ...args);
    this["fc27GgRatings"] = (...args) => this.request("futgg-fc27-gg-ratings", ...args);
    this["fc27ManagerFacets"] = (...args) => this.request("futgg-fc27-manager-facets", ...args);
    this["fc27ManagerLeagues"] = (...args) => this.request("futgg-fc27-manager-leagues", ...args);
    this["fc27Managers"] = (...args) => this.request("futgg-fc27-managers", ...args);
    this["fc27Manager"] = (...args) => this.request("futgg-fc27-manager", ...args);
    this["fc27MiscPrices"] = (...args) => this.request("futgg-fc27-misc-prices", ...args);
    this["fc27ObjectiveCategories"] = (...args) => this.request("futgg-fc27-objective-categories", ...args);
    this["fc27ObjectiveGroups"] = (...args) => this.request("futgg-fc27-objective-groups", ...args);
    this["fc27ObjectiveGroupByEa"] = (...args) => this.request("futgg-fc27-objective-group-by-ea", ...args);
    this["fc27ObjectiveGroupByObjective"] = (...args) => this.request("futgg-fc27-objective-group-by-objective", ...args);
    this["fc27ObjectiveGroup"] = (...args) => this.request("futgg-fc27-objective-group", ...args);
    this["fc27PlayerSorts"] = (...args) => this.request("futgg-fc27-player-sorts", ...args);
    this["fc27Players"] = (...args) => this.request("futgg-fc27-players", ...args);
    this["fc27PriceIndex"] = (...args) => this.request("futgg-fc27-price-index", ...args);
    this["fc27PriceRangeChanges"] = (...args) => this.request("futgg-fc27-price-range-changes", ...args);
    this["fc27Prices"] = (...args) => this.request("futgg-fc27-prices", ...args);
    this["fc27RecentChanges"] = (...args) => this.request("futgg-fc27-recent-changes", ...args);
    this["fc27Rush"] = (...args) => this.request("futgg-fc27-rush", ...args);
    this["fc27SbcCategories"] = (...args) => this.request("futgg-fc27-sbc-categories", ...args);
    this["fc27SbcSets"] = (...args) => this.request("futgg-fc27-sbc-sets", ...args);
    this["fc27SbcSetByChallenge"] = (...args) => this.request("futgg-fc27-sbc-set-by-challenge", ...args);
    this["fc27SbcSetByEa"] = (...args) => this.request("futgg-fc27-sbc-set-by-ea", ...args);
    this["fc27SbcSet"] = (...args) => this.request("futgg-fc27-sbc-set", ...args);
    this["fc27SeasonPass"] = (...args) => this.request("futgg-fc27-season-pass", ...args);
  }
}

export { FUTGGClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default FUTGGClient;
