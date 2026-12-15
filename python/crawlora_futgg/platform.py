"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class FUTGGClient(CrawloraClient):
    """Synchronous FUT.GG API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-futgg-python/0.1.0')
        super().__init__(*args, **kwargs)

    def fc27_campaign_squads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-campaign-squads', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_cheapest_by_rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-cheapest-by-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_cheapest_price_per_rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-cheapest-price-per-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_chemistry_style_roles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-chemistry-style-roles', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_definitions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-definitions', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_evolutions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-evolutions', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_evolution(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-evolution', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_gg_rating_ranks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-gg-rating-ranks', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_gg_ratings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-gg-ratings', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_manager_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-manager-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_manager_leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-manager-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_managers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-managers', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_manager(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-manager', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_misc_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-misc-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_objective_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-objective-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_objective_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-objective-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_objective_group_by_ea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-objective-group-by-ea', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_objective_group_by_objective(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-objective-group-by-objective', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_objective_group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-objective-group', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_player_sorts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-player-sorts', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_price_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-price-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_price_range_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-price-range-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_recent_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-recent-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_rush(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-rush', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_sbc_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-sbc-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_sbc_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-sbc-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_sbc_set_by_challenge(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-sbc-set-by-challenge', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_sbc_set_by_ea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-sbc-set-by-ea', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_sbc_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-sbc-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def fc27_season_pass(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('futgg-fc27-season-pass', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFUTGGClient(AsyncCrawloraClient):
    """Asynchronous FUT.GG API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-futgg-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def fc27_campaign_squads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-campaign-squads', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_cheapest_by_rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-cheapest-by-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_cheapest_price_per_rating(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-cheapest-price-per-rating', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_chemistry_style_roles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-chemistry-style-roles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_definitions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-definitions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_evolutions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-evolutions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_evolution(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-evolution', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_gg_rating_ranks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-gg-rating-ranks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_gg_ratings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-gg-ratings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_manager_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-manager-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_manager_leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-manager-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_managers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-managers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_manager(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-manager', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_misc_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-misc-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_objective_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-objective-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_objective_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-objective-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_objective_group_by_ea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-objective-group-by-ea', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_objective_group_by_objective(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-objective-group-by-objective', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_objective_group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-objective-group', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_player_sorts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-player-sorts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_price_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-price-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_price_range_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-price-range-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_recent_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-recent-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_rush(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-rush', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_sbc_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-sbc-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_sbc_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-sbc-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_sbc_set_by_challenge(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-sbc-set-by-challenge', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_sbc_set_by_ea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-sbc-set-by-ea', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_sbc_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-sbc-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fc27_season_pass(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('futgg-fc27-season-pass', params, response_type=response_type, timeout=timeout, headers=headers)
