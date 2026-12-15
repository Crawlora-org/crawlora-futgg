from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelFutggResponseDoc = TypedDict('ModelFutggResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelFutggPriceRangeResponseDoc = TypedDict('ModelFutggPriceRangeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelFutggPriceRangePage = TypedDict('ModelFutggPriceRangePage', {
    'items': NotRequired[list[ModelFutggPriceRangeChange]],
    'nextCursor': NotRequired[int],
}, total=False)

ModelFutggPriceRangeChange = TypedDict('ModelFutggPriceRangeChange', {
    'id': NotRequired[int],
    'marketObservedAt': NotRequired[str],
    'maxPrice': NotRequired[int],
    'minPrice': NotRequired[int],
    'observedAt': NotRequired[str],
    'player': NotRequired[ModelFutggPriceRangePlayer],
    'previousMaxPrice': NotRequired[int],
    'previousMinPrice': NotRequired[int],
    'previousRangeObservedAt': NotRequired[str],
    'wasExtinct': NotRequired[bool],
}, total=False)

ModelFutggPriceRangePlayer = TypedDict('ModelFutggPriceRangePlayer', {
    'clubImageUrl': NotRequired[str],
    'eaId': NotRequired[int],
    'firstName': NotRequired[str],
    'imageUrl': NotRequired[str],
    'isDynamic': NotRequired[bool],
    'lastName': NotRequired[str],
    'leagueImageUrl': NotRequired[str],
    'name': NotRequired[str],
    'nationImageUrl': NotRequired[str],
    'nickname': NotRequired[str],
    'overall': NotRequired[int],
    'position': NotRequired[str],
    'rarity': NotRequired[str],
    'rarityImageUrl': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFutggPlayerSortResponseDoc = TypedDict('ModelFutggPlayerSortResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFutggPlayerSortCatalog],
    'msg': NotRequired[str],
}, total=False)

ModelFutggPlayerSortCatalog = TypedDict('ModelFutggPlayerSortCatalog', {
    'game': NotRequired[str],
    'groups': NotRequired[list[ModelFutggPlayerSortGroup]],
    'platform': NotRequired[str],
}, total=False)

ModelFutggPlayerSortGroup = TypedDict('ModelFutggPlayerSortGroup', {
    'label': NotRequired[str],
    'values': NotRequired[list[ModelFutggPlayerSortChoice]],
}, total=False)

ModelFutggPlayerSortChoice = TypedDict('ModelFutggPlayerSortChoice', {
    'ascending': NotRequired[str],
    'descending': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelFutggCampaignSquadResponseDoc = TypedDict('ModelFutggCampaignSquadResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFutggCampaignSquadCatalog],
    'msg': NotRequired[str],
}, total=False)

ModelFutggCampaignSquadCatalog = TypedDict('ModelFutggCampaignSquadCatalog', {
    'raritySquads': NotRequired[list[ModelFutggCampaignSquad]],
}, total=False)

ModelFutggCampaignSquad = TypedDict('ModelFutggCampaignSquad', {
    'color': NotRequired[str],
    'highlightedPlayersEaIds': NotRequired[list[int]],
    'id': NotRequired[int],
    'imagePath': NotRequired[str],
    'imageUrl': NotRequired[str],
    'name': NotRequired[str],
    'rarityEaIds': NotRequired[list[int]],
    'rarityGroupId': NotRequired[int],
    'releaseDate': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

FutggFc27CampaignSquadsResponse = ModelFutggCampaignSquadResponseDoc
FutggFc27CampaignSquadsParams = TypedDict('FutggFc27CampaignSquadsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27CatalogResponse = ModelFutggResponseDoc
FutggFc27CatalogParams = TypedDict('FutggFc27CatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27CheapestByRatingResponse = ModelFutggResponseDoc
FutggFc27CheapestByRatingParams = TypedDict('FutggFc27CheapestByRatingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
}, total=False)

FutggFc27CheapestPricePerRatingResponse = ModelFutggResponseDoc
FutggFc27CheapestPricePerRatingParams = TypedDict('FutggFc27CheapestPricePerRatingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27ChemistryStyleRolesResponse = ModelFutggResponseDoc
FutggFc27ChemistryStyleRolesParams = TypedDict('FutggFc27ChemistryStyleRolesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27DefinitionsResponse = ModelFutggResponseDoc
FutggFc27DefinitionsParams = TypedDict('FutggFc27DefinitionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
}, total=False)

FutggFc27EvolutionsResponse = ModelFutggResponseDoc
FutggFc27EvolutionsParams = TypedDict('FutggFc27EvolutionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'name': NotRequired[str],
    'only_expired': NotRequired[bool],
    'include_cosmetics': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27EvolutionResponse = ModelFutggResponseDoc
FutggFc27EvolutionParams = TypedDict('FutggFc27EvolutionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

FutggFc27GgRatingRanksResponse = ModelFutggResponseDoc
FutggFc27GgRatingRanksParams = TypedDict('FutggFc27GgRatingRanksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27GgRatingsResponse = ModelFutggResponseDoc
FutggFc27GgRatingsParams = TypedDict('FutggFc27GgRatingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27ManagerFacetsResponse = ModelFutggResponseDoc
FutggFc27ManagerFacetsParams = TypedDict('FutggFc27ManagerFacetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27ManagerLeaguesResponse = ModelFutggResponseDoc
FutggFc27ManagerLeaguesParams = TypedDict('FutggFc27ManagerLeaguesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27ManagersResponse = ModelFutggResponseDoc
FutggFc27ManagersParams = TypedDict('FutggFc27ManagersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'quality': NotRequired[Literal['all', 'bronze', 'silver', 'gold']],
    'extinct': NotRequired[Literal['all', 'only', 'hide']],
    'q': NotRequired[str],
    'nation': NotRequired[int],
    'league': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

FutggFc27ManagerResponse = ModelFutggResponseDoc
FutggFc27ManagerParams = TypedDict('FutggFc27ManagerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

FutggFc27MiscPricesResponse = ModelFutggResponseDoc
FutggFc27MiscPricesParams = TypedDict('FutggFc27MiscPricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'platform': Required[Literal['ps5', 'pc']],
}, total=False)

FutggFc27ObjectiveCategoriesResponse = ModelFutggResponseDoc
FutggFc27ObjectiveCategoriesParams = TypedDict('FutggFc27ObjectiveCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27ObjectiveGroupsResponse = ModelFutggResponseDoc
FutggFc27ObjectiveGroupsParams = TypedDict('FutggFc27ObjectiveGroupsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['coming-soon', 'foundations', 'seasonal', 'campaigns', 'live-events', 'milestones', 'mastery', 'fc-pro']],
    'no_pagination': NotRequired[bool],
    'hide_expired': NotRequired[bool],
    'include_unreleased': NotRequired[bool],
}, total=False)

FutggFc27ObjectiveGroupByEaResponse = ModelFutggResponseDoc
FutggFc27ObjectiveGroupByEaParams = TypedDict('FutggFc27ObjectiveGroupByEaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByObjectiveResponse = ModelFutggResponseDoc
FutggFc27ObjectiveGroupByObjectiveParams = TypedDict('FutggFc27ObjectiveGroupByObjectiveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupResponse = ModelFutggResponseDoc
FutggFc27ObjectiveGroupParams = TypedDict('FutggFc27ObjectiveGroupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

FutggFc27PlayerSortsResponse = ModelFutggPlayerSortResponseDoc
FutggFc27PlayerSortsParams = TypedDict('FutggFc27PlayerSortsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'platform': NotRequired[Literal['console', 'pc']],
}, total=False)

FutggFc27PlayersResponse = ModelFutggResponseDoc
FutggFc27PlayersParams = TypedDict('FutggFc27PlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
    'page': NotRequired[int],
    'count': NotRequired[int],
    'sorts': NotRequired[Literal['-attribute_acceleration', '-attribute_aggression', '-attribute_agility', '-attribute_balance', '-attribute_ball_control', '-attribute_composure', '-attribute_crossing', '-attribute_curve', '-attribute_defensive_awareness', '-attribute_dribbling', '-attribute_finishing', '-attribute_fk_accuracy', '-attribute_gk_diving', '-attribute_gk_handling', '-attribute_gk_kicking', '-attribute_gk_positioning', '-attribute_gk_reflexes', '-attribute_heading_accuracy', '-attribute_interceptions', '-attribute_jumping', '-attribute_long_passing', '-attribute_long_shots', '-attribute_penalties', '-attribute_positioning', '-attribute_reactions', '-attribute_short_passing', '-attribute_shot_power', '-attribute_sliding_tackle', '-attribute_sprint_speed', '-attribute_stamina', '-attribute_standing_tackle', '-attribute_strength', '-attribute_vision', '-attribute_volleys', '-created_at', '-current_price', '-face_defending', '-face_dribbling', '-face_pace', '-face_passing', '-face_physicality', '-face_shooting', '-gg_rating', '-gk_face_diving', '-gk_face_handling', '-gk_face_kicking', '-gk_face_positioning', '-gk_face_reflexes', '-gk_face_speed', '-grading_score', '-number_of_all_playstyles', '-number_of_playstyles', '-number_of_playstyles_plus', '-overall', '-pc_current_price', '-pos_0_gg_rating', '-pos_10_gg_rating', '-pos_12_gg_rating', '-pos_14_gg_rating', '-pos_16_gg_rating', '-pos_18_gg_rating', '-pos_23_gg_rating', '-pos_25_gg_rating', '-pos_27_gg_rating', '-pos_3_gg_rating', '-pos_5_gg_rating', '-pos_7_gg_rating', '-role_10_gg_rating', '-role_11_gg_rating', '-role_12_gg_rating', '-role_13_gg_rating', '-role_14_gg_rating', '-role_15_gg_rating', '-role_16_gg_rating', '-role_17_gg_rating', '-role_1_gg_rating', '-role_23_gg_rating', '-role_24_gg_rating', '-role_25_gg_rating', '-role_26_gg_rating', '-role_27_gg_rating', '-role_2_gg_rating', '-role_37_gg_rating', '-role_38_gg_rating', '-role_39_gg_rating', '-role_3_gg_rating', '-role_40_gg_rating', '-role_45_gg_rating', '-role_46_gg_rating', '-role_47_gg_rating', '-role_48_gg_rating', '-role_49_gg_rating', '-role_4_gg_rating', '-role_50_gg_rating', '-role_51_gg_rating', '-role_52_gg_rating', '-role_53_gg_rating', '-role_54_gg_rating', '-role_55_gg_rating', '-role_56_gg_rating', '-role_57_gg_rating', '-role_58_gg_rating', '-role_5_gg_rating', '-role_63_gg_rating', '-role_64_gg_rating', '-role_65_gg_rating', '-role_66_gg_rating', '-role_6_gg_rating', '-role_71_gg_rating', '-role_72_gg_rating', '-role_74_gg_rating', '-role_75_gg_rating', '-role_7_gg_rating', '-role_8_gg_rating', '-role_9_gg_rating', '-total_face_stats', '-total_igs', 'attribute_acceleration', 'attribute_aggression', 'attribute_agility', 'attribute_balance', 'attribute_ball_control', 'attribute_composure', 'attribute_crossing', 'attribute_curve', 'attribute_defensive_awareness', 'attribute_dribbling', 'attribute_finishing', 'attribute_fk_accuracy', 'attribute_gk_diving', 'attribute_gk_handling', 'attribute_gk_kicking', 'attribute_gk_positioning', 'attribute_gk_reflexes', 'attribute_heading_accuracy', 'attribute_interceptions', 'attribute_jumping', 'attribute_long_passing', 'attribute_long_shots', 'attribute_penalties', 'attribute_positioning', 'attribute_reactions', 'attribute_short_passing', 'attribute_shot_power', 'attribute_sliding_tackle', 'attribute_sprint_speed', 'attribute_stamina', 'attribute_standing_tackle', 'attribute_strength', 'attribute_vision', 'attribute_volleys', 'created_at', 'current_price', 'face_defending', 'face_dribbling', 'face_pace', 'face_passing', 'face_physicality', 'face_shooting', 'gg_rating', 'gk_face_diving', 'gk_face_handling', 'gk_face_kicking', 'gk_face_positioning', 'gk_face_reflexes', 'gk_face_speed', 'grading_score', 'number_of_all_playstyles', 'number_of_playstyles', 'number_of_playstyles_plus', 'overall', 'pc_current_price', 'pos_0_gg_rating', 'pos_10_gg_rating', 'pos_12_gg_rating', 'pos_14_gg_rating', 'pos_16_gg_rating', 'pos_18_gg_rating', 'pos_23_gg_rating', 'pos_25_gg_rating', 'pos_27_gg_rating', 'pos_3_gg_rating', 'pos_5_gg_rating', 'pos_7_gg_rating', 'role_10_gg_rating', 'role_11_gg_rating', 'role_12_gg_rating', 'role_13_gg_rating', 'role_14_gg_rating', 'role_15_gg_rating', 'role_16_gg_rating', 'role_17_gg_rating', 'role_1_gg_rating', 'role_23_gg_rating', 'role_24_gg_rating', 'role_25_gg_rating', 'role_26_gg_rating', 'role_27_gg_rating', 'role_2_gg_rating', 'role_37_gg_rating', 'role_38_gg_rating', 'role_39_gg_rating', 'role_3_gg_rating', 'role_40_gg_rating', 'role_45_gg_rating', 'role_46_gg_rating', 'role_47_gg_rating', 'role_48_gg_rating', 'role_49_gg_rating', 'role_4_gg_rating', 'role_50_gg_rating', 'role_51_gg_rating', 'role_52_gg_rating', 'role_53_gg_rating', 'role_54_gg_rating', 'role_55_gg_rating', 'role_56_gg_rating', 'role_57_gg_rating', 'role_58_gg_rating', 'role_5_gg_rating', 'role_63_gg_rating', 'role_64_gg_rating', 'role_65_gg_rating', 'role_66_gg_rating', 'role_6_gg_rating', 'role_71_gg_rating', 'role_72_gg_rating', 'role_74_gg_rating', 'role_75_gg_rating', 'role_7_gg_rating', 'role_8_gg_rating', 'role_9_gg_rating', 'total_face_stats', 'total_igs']],
}, total=False)

FutggFc27PriceIndexResponse = ModelFutggResponseDoc
FutggFc27PriceIndexParams = TypedDict('FutggFc27PriceIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27PriceRangeChangesResponse = ModelFutggPriceRangeResponseDoc
FutggFc27PriceRangeChangesParams = TypedDict('FutggFc27PriceRangeChangesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'extinct': NotRequired[Literal['yes']],
    'before': NotRequired[int],
}, total=False)

FutggFc27PricesResponse = ModelFutggResponseDoc
FutggFc27PricesParams = TypedDict('FutggFc27PricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'dataset': NotRequired[Literal['player-prices-ps5', 'player-prices-pc', 'player-prices-ps5-dyn', 'player-prices-pc-dyn']],
}, total=False)

FutggFc27RecentChangesResponse = ModelFutggResponseDoc
FutggFc27RecentChangesParams = TypedDict('FutggFc27RecentChangesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

FutggFc27RushResponse = ModelFutggResponseDoc
FutggFc27RushParams = TypedDict('FutggFc27RushParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27SbcCategoriesResponse = ModelFutggResponseDoc
FutggFc27SbcCategoriesParams = TypedDict('FutggFc27SbcCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FutggFc27SbcSetsResponse = ModelFutggResponseDoc
FutggFc27SbcSetsParams = TypedDict('FutggFc27SbcSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['players', 'upgrades', 'challenges', 'foundations']],
    'search': NotRequired[str],
    'expired_only': NotRequired[bool],
    'expiring_soon': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27SbcSetByChallengeResponse = ModelFutggResponseDoc
FutggFc27SbcSetByChallengeParams = TypedDict('FutggFc27SbcSetByChallengeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByEaResponse = ModelFutggResponseDoc
FutggFc27SbcSetByEaParams = TypedDict('FutggFc27SbcSetByEaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetResponse = ModelFutggResponseDoc
FutggFc27SbcSetParams = TypedDict('FutggFc27SbcSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

FutggFc27SeasonPassResponse = ModelFutggResponseDoc
FutggFc27SeasonPassParams = TypedDict('FutggFc27SeasonPassParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class FutggGroup:
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsTextResponseParams]) -> str: ...
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsDefaultParams]) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogTextResponseParams]) -> str: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogDefaultParams]) -> FutggFc27CatalogResponse: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingTextResponseParams]) -> str: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingDefaultParams]) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingTextResponseParams]) -> str: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingDefaultParams]) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesTextResponseParams]) -> str: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesDefaultParams]) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsTextResponseParams]) -> str: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsDefaultParams]) -> FutggFc27DefinitionsResponse: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsTextResponseParams]) -> str: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsDefaultParams]) -> FutggFc27EvolutionsResponse: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionTextResponseParams]) -> str: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionDefaultParams]) -> FutggFc27EvolutionResponse: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksTextResponseParams]) -> str: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksDefaultParams]) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsTextResponseParams]) -> str: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsDefaultParams]) -> FutggFc27GgRatingsResponse: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsTextResponseParams]) -> str: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsDefaultParams]) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesTextResponseParams]) -> str: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesDefaultParams]) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersTextResponseParams]) -> str: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersDefaultParams]) -> FutggFc27ManagersResponse: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerTextResponseParams]) -> str: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerDefaultParams]) -> FutggFc27ManagerResponse: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesTextResponseParams]) -> str: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesDefaultParams]) -> FutggFc27MiscPricesResponse: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesDefaultParams]) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsDefaultParams]) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaDefaultParams]) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveDefaultParams]) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupDefaultParams]) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsTextResponseParams]) -> str: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsDefaultParams]) -> FutggFc27PlayerSortsResponse: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersTextResponseParams]) -> str: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersDefaultParams]) -> FutggFc27PlayersResponse: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexTextResponseParams]) -> str: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexDefaultParams]) -> FutggFc27PriceIndexResponse: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesTextResponseParams]) -> str: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesDefaultParams]) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesTextResponseParams]) -> str: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesDefaultParams]) -> FutggFc27PricesResponse: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesTextResponseParams]) -> str: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesDefaultParams]) -> FutggFc27RecentChangesResponse: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushTextResponseParams]) -> str: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushDefaultParams]) -> FutggFc27RushResponse: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesDefaultParams]) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsDefaultParams]) -> FutggFc27SbcSetsResponse: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeDefaultParams]) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaDefaultParams]) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetDefaultParams]) -> FutggFc27SbcSetResponse: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassTextResponseParams]) -> str: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassDefaultParams]) -> FutggFc27SeasonPassResponse: ...

OperationId = Literal[
    'futgg-fc27-campaign-squads',
    'futgg-fc27-catalog',
    'futgg-fc27-cheapest-by-rating',
    'futgg-fc27-cheapest-price-per-rating',
    'futgg-fc27-chemistry-style-roles',
    'futgg-fc27-definitions',
    'futgg-fc27-evolutions',
    'futgg-fc27-evolution',
    'futgg-fc27-gg-rating-ranks',
    'futgg-fc27-gg-ratings',
    'futgg-fc27-manager-facets',
    'futgg-fc27-manager-leagues',
    'futgg-fc27-managers',
    'futgg-fc27-manager',
    'futgg-fc27-misc-prices',
    'futgg-fc27-objective-categories',
    'futgg-fc27-objective-groups',
    'futgg-fc27-objective-group-by-ea',
    'futgg-fc27-objective-group-by-objective',
    'futgg-fc27-objective-group',
    'futgg-fc27-player-sorts',
    'futgg-fc27-players',
    'futgg-fc27-price-index',
    'futgg-fc27-price-range-changes',
    'futgg-fc27-prices',
    'futgg-fc27-recent-changes',
    'futgg-fc27-rush',
    'futgg-fc27-sbc-categories',
    'futgg-fc27-sbc-sets',
    'futgg-fc27-sbc-set-by-challenge',
    'futgg-fc27-sbc-set-by-ea',
    'futgg-fc27-sbc-set',
    'futgg-fc27-season-pass',
]

class CrawloraClient:
    futgg: FutggGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-campaign-squads'],
        params: FutggFc27CampaignSquadsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-catalog'],
        params: FutggFc27CatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-cheapest-by-rating'],
        params: FutggFc27CheapestByRatingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-cheapest-price-per-rating'],
        params: FutggFc27CheapestPricePerRatingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-chemistry-style-roles'],
        params: FutggFc27ChemistryStyleRolesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-definitions'],
        params: FutggFc27DefinitionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27DefinitionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-evolutions'],
        params: FutggFc27EvolutionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27EvolutionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-evolution'],
        params: FutggFc27EvolutionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27EvolutionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-gg-rating-ranks'],
        params: FutggFc27GgRatingRanksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-gg-ratings'],
        params: FutggFc27GgRatingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27GgRatingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-manager-facets'],
        params: FutggFc27ManagerFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-manager-leagues'],
        params: FutggFc27ManagerLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-managers'],
        params: FutggFc27ManagersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-manager'],
        params: FutggFc27ManagerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-misc-prices'],
        params: FutggFc27MiscPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27MiscPricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-objective-categories'],
        params: FutggFc27ObjectiveCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-objective-groups'],
        params: FutggFc27ObjectiveGroupsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-objective-group-by-ea'],
        params: FutggFc27ObjectiveGroupByEaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-objective-group-by-objective'],
        params: FutggFc27ObjectiveGroupByObjectiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-objective-group'],
        params: FutggFc27ObjectiveGroupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-player-sorts'],
        params: FutggFc27PlayerSortsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PlayerSortsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-players'],
        params: FutggFc27PlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-price-index'],
        params: FutggFc27PriceIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PriceIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-price-range-changes'],
        params: FutggFc27PriceRangeChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-prices'],
        params: FutggFc27PricesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-recent-changes'],
        params: FutggFc27RecentChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27RecentChangesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-rush'],
        params: FutggFc27RushParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27RushResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-sbc-categories'],
        params: FutggFc27SbcCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-sbc-sets'],
        params: FutggFc27SbcSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-sbc-set-by-challenge'],
        params: FutggFc27SbcSetByChallengeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-sbc-set-by-ea'],
        params: FutggFc27SbcSetByEaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-sbc-set'],
        params: FutggFc27SbcSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['futgg-fc27-season-pass'],
        params: FutggFc27SeasonPassParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SeasonPassResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-campaign-squads'],
        params: FutggFc27CampaignSquadsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-catalog'],
        params: FutggFc27CatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-cheapest-by-rating'],
        params: FutggFc27CheapestByRatingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-cheapest-price-per-rating'],
        params: FutggFc27CheapestPricePerRatingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-chemistry-style-roles'],
        params: FutggFc27ChemistryStyleRolesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-definitions'],
        params: FutggFc27DefinitionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27DefinitionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-evolutions'],
        params: FutggFc27EvolutionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27EvolutionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-evolution'],
        params: FutggFc27EvolutionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27EvolutionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-gg-rating-ranks'],
        params: FutggFc27GgRatingRanksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-gg-ratings'],
        params: FutggFc27GgRatingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27GgRatingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-manager-facets'],
        params: FutggFc27ManagerFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-manager-leagues'],
        params: FutggFc27ManagerLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-managers'],
        params: FutggFc27ManagersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-manager'],
        params: FutggFc27ManagerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ManagerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-misc-prices'],
        params: FutggFc27MiscPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27MiscPricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-objective-categories'],
        params: FutggFc27ObjectiveCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-objective-groups'],
        params: FutggFc27ObjectiveGroupsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-objective-group-by-ea'],
        params: FutggFc27ObjectiveGroupByEaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-objective-group-by-objective'],
        params: FutggFc27ObjectiveGroupByObjectiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-objective-group'],
        params: FutggFc27ObjectiveGroupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-player-sorts'],
        params: FutggFc27PlayerSortsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PlayerSortsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-players'],
        params: FutggFc27PlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-price-index'],
        params: FutggFc27PriceIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PriceIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-price-range-changes'],
        params: FutggFc27PriceRangeChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-prices'],
        params: FutggFc27PricesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27PricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-recent-changes'],
        params: FutggFc27RecentChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27RecentChangesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-rush'],
        params: FutggFc27RushParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27RushResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-sbc-categories'],
        params: FutggFc27SbcCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-sbc-sets'],
        params: FutggFc27SbcSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-sbc-set-by-challenge'],
        params: FutggFc27SbcSetByChallengeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-sbc-set-by-ea'],
        params: FutggFc27SbcSetByEaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-sbc-set'],
        params: FutggFc27SbcSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SbcSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['futgg-fc27-season-pass'],
        params: FutggFc27SeasonPassParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FutggFc27SeasonPassResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class FUTGGClient(CrawloraClient):
    def __enter__(self) -> FUTGGClient: ...
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsTextResponseParams]) -> str: ...
    @overload
    def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsDefaultParams]) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogTextResponseParams]) -> str: ...
    @overload
    def fc27_catalog(self, **params: Unpack[FutggFc27CatalogDefaultParams]) -> FutggFc27CatalogResponse: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingTextResponseParams]) -> str: ...
    @overload
    def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingDefaultParams]) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingTextResponseParams]) -> str: ...
    @overload
    def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingDefaultParams]) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesTextResponseParams]) -> str: ...
    @overload
    def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesDefaultParams]) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsTextResponseParams]) -> str: ...
    @overload
    def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsDefaultParams]) -> FutggFc27DefinitionsResponse: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsTextResponseParams]) -> str: ...
    @overload
    def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsDefaultParams]) -> FutggFc27EvolutionsResponse: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionTextResponseParams]) -> str: ...
    @overload
    def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionDefaultParams]) -> FutggFc27EvolutionResponse: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksTextResponseParams]) -> str: ...
    @overload
    def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksDefaultParams]) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsTextResponseParams]) -> str: ...
    @overload
    def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsDefaultParams]) -> FutggFc27GgRatingsResponse: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsTextResponseParams]) -> str: ...
    @overload
    def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsDefaultParams]) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesTextResponseParams]) -> str: ...
    @overload
    def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesDefaultParams]) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersTextResponseParams]) -> str: ...
    @overload
    def fc27_managers(self, **params: Unpack[FutggFc27ManagersDefaultParams]) -> FutggFc27ManagersResponse: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerTextResponseParams]) -> str: ...
    @overload
    def fc27_manager(self, **params: Unpack[FutggFc27ManagerDefaultParams]) -> FutggFc27ManagerResponse: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesTextResponseParams]) -> str: ...
    @overload
    def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesDefaultParams]) -> FutggFc27MiscPricesResponse: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesDefaultParams]) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsDefaultParams]) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaDefaultParams]) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveDefaultParams]) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupTextResponseParams]) -> str: ...
    @overload
    def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupDefaultParams]) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsTextResponseParams]) -> str: ...
    @overload
    def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsDefaultParams]) -> FutggFc27PlayerSortsResponse: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersTextResponseParams]) -> str: ...
    @overload
    def fc27_players(self, **params: Unpack[FutggFc27PlayersDefaultParams]) -> FutggFc27PlayersResponse: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexTextResponseParams]) -> str: ...
    @overload
    def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexDefaultParams]) -> FutggFc27PriceIndexResponse: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesTextResponseParams]) -> str: ...
    @overload
    def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesDefaultParams]) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesTextResponseParams]) -> str: ...
    @overload
    def fc27_prices(self, **params: Unpack[FutggFc27PricesDefaultParams]) -> FutggFc27PricesResponse: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesTextResponseParams]) -> str: ...
    @overload
    def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesDefaultParams]) -> FutggFc27RecentChangesResponse: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushTextResponseParams]) -> str: ...
    @overload
    def fc27_rush(self, **params: Unpack[FutggFc27RushDefaultParams]) -> FutggFc27RushResponse: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesDefaultParams]) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsDefaultParams]) -> FutggFc27SbcSetsResponse: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeDefaultParams]) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaDefaultParams]) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetTextResponseParams]) -> str: ...
    @overload
    def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetDefaultParams]) -> FutggFc27SbcSetResponse: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassStreamParams]) -> BinaryIO: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassTextResponseParams]) -> str: ...
    @overload
    def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassDefaultParams]) -> FutggFc27SeasonPassResponse: ...

class AsyncFUTGGClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFUTGGClient: ...
    futgg: _AsyncFutggGroup
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsTextResponseParams]) -> str: ...
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsDefaultParams]) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogTextResponseParams]) -> str: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogDefaultParams]) -> FutggFc27CatalogResponse: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingTextResponseParams]) -> str: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingDefaultParams]) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingTextResponseParams]) -> str: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingDefaultParams]) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesTextResponseParams]) -> str: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesDefaultParams]) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsTextResponseParams]) -> str: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsDefaultParams]) -> FutggFc27DefinitionsResponse: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsTextResponseParams]) -> str: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsDefaultParams]) -> FutggFc27EvolutionsResponse: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionTextResponseParams]) -> str: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionDefaultParams]) -> FutggFc27EvolutionResponse: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksTextResponseParams]) -> str: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksDefaultParams]) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsTextResponseParams]) -> str: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsDefaultParams]) -> FutggFc27GgRatingsResponse: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsDefaultParams]) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesDefaultParams]) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersTextResponseParams]) -> str: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersDefaultParams]) -> FutggFc27ManagersResponse: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerDefaultParams]) -> FutggFc27ManagerResponse: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesTextResponseParams]) -> str: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesDefaultParams]) -> FutggFc27MiscPricesResponse: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesDefaultParams]) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsDefaultParams]) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaDefaultParams]) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveDefaultParams]) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupDefaultParams]) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsTextResponseParams]) -> str: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsDefaultParams]) -> FutggFc27PlayerSortsResponse: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersTextResponseParams]) -> str: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersDefaultParams]) -> FutggFc27PlayersResponse: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexTextResponseParams]) -> str: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexDefaultParams]) -> FutggFc27PriceIndexResponse: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesTextResponseParams]) -> str: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesDefaultParams]) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesTextResponseParams]) -> str: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesDefaultParams]) -> FutggFc27PricesResponse: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesTextResponseParams]) -> str: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesDefaultParams]) -> FutggFc27RecentChangesResponse: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushTextResponseParams]) -> str: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushDefaultParams]) -> FutggFc27RushResponse: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesDefaultParams]) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsDefaultParams]) -> FutggFc27SbcSetsResponse: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeDefaultParams]) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaDefaultParams]) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetDefaultParams]) -> FutggFc27SbcSetResponse: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassTextResponseParams]) -> str: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassDefaultParams]) -> FutggFc27SeasonPassResponse: ...

class _AsyncFutggGroup:
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsTextResponseParams]) -> str: ...
    @overload
    async def fc27_campaign_squads(self, **params: Unpack[FutggFc27CampaignSquadsDefaultParams]) -> FutggFc27CampaignSquadsResponse: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogTextResponseParams]) -> str: ...
    @overload
    async def fc27_catalog(self, **params: Unpack[FutggFc27CatalogDefaultParams]) -> FutggFc27CatalogResponse: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingTextResponseParams]) -> str: ...
    @overload
    async def fc27_cheapest_by_rating(self, **params: Unpack[FutggFc27CheapestByRatingDefaultParams]) -> FutggFc27CheapestByRatingResponse: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingTextResponseParams]) -> str: ...
    @overload
    async def fc27_cheapest_price_per_rating(self, **params: Unpack[FutggFc27CheapestPricePerRatingDefaultParams]) -> FutggFc27CheapestPricePerRatingResponse: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesTextResponseParams]) -> str: ...
    @overload
    async def fc27_chemistry_style_roles(self, **params: Unpack[FutggFc27ChemistryStyleRolesDefaultParams]) -> FutggFc27ChemistryStyleRolesResponse: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsTextResponseParams]) -> str: ...
    @overload
    async def fc27_definitions(self, **params: Unpack[FutggFc27DefinitionsDefaultParams]) -> FutggFc27DefinitionsResponse: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsTextResponseParams]) -> str: ...
    @overload
    async def fc27_evolutions(self, **params: Unpack[FutggFc27EvolutionsDefaultParams]) -> FutggFc27EvolutionsResponse: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionTextResponseParams]) -> str: ...
    @overload
    async def fc27_evolution(self, **params: Unpack[FutggFc27EvolutionDefaultParams]) -> FutggFc27EvolutionResponse: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksTextResponseParams]) -> str: ...
    @overload
    async def fc27_gg_rating_ranks(self, **params: Unpack[FutggFc27GgRatingRanksDefaultParams]) -> FutggFc27GgRatingRanksResponse: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsTextResponseParams]) -> str: ...
    @overload
    async def fc27_gg_ratings(self, **params: Unpack[FutggFc27GgRatingsDefaultParams]) -> FutggFc27GgRatingsResponse: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager_facets(self, **params: Unpack[FutggFc27ManagerFacetsDefaultParams]) -> FutggFc27ManagerFacetsResponse: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager_leagues(self, **params: Unpack[FutggFc27ManagerLeaguesDefaultParams]) -> FutggFc27ManagerLeaguesResponse: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersTextResponseParams]) -> str: ...
    @overload
    async def fc27_managers(self, **params: Unpack[FutggFc27ManagersDefaultParams]) -> FutggFc27ManagersResponse: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerTextResponseParams]) -> str: ...
    @overload
    async def fc27_manager(self, **params: Unpack[FutggFc27ManagerDefaultParams]) -> FutggFc27ManagerResponse: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesTextResponseParams]) -> str: ...
    @overload
    async def fc27_misc_prices(self, **params: Unpack[FutggFc27MiscPricesDefaultParams]) -> FutggFc27MiscPricesResponse: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_categories(self, **params: Unpack[FutggFc27ObjectiveCategoriesDefaultParams]) -> FutggFc27ObjectiveCategoriesResponse: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_groups(self, **params: Unpack[FutggFc27ObjectiveGroupsDefaultParams]) -> FutggFc27ObjectiveGroupsResponse: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group_by_ea(self, **params: Unpack[FutggFc27ObjectiveGroupByEaDefaultParams]) -> FutggFc27ObjectiveGroupByEaResponse: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group_by_objective(self, **params: Unpack[FutggFc27ObjectiveGroupByObjectiveDefaultParams]) -> FutggFc27ObjectiveGroupByObjectiveResponse: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupTextResponseParams]) -> str: ...
    @overload
    async def fc27_objective_group(self, **params: Unpack[FutggFc27ObjectiveGroupDefaultParams]) -> FutggFc27ObjectiveGroupResponse: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsTextResponseParams]) -> str: ...
    @overload
    async def fc27_player_sorts(self, **params: Unpack[FutggFc27PlayerSortsDefaultParams]) -> FutggFc27PlayerSortsResponse: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersTextResponseParams]) -> str: ...
    @overload
    async def fc27_players(self, **params: Unpack[FutggFc27PlayersDefaultParams]) -> FutggFc27PlayersResponse: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexTextResponseParams]) -> str: ...
    @overload
    async def fc27_price_index(self, **params: Unpack[FutggFc27PriceIndexDefaultParams]) -> FutggFc27PriceIndexResponse: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesTextResponseParams]) -> str: ...
    @overload
    async def fc27_price_range_changes(self, **params: Unpack[FutggFc27PriceRangeChangesDefaultParams]) -> FutggFc27PriceRangeChangesResponse: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesTextResponseParams]) -> str: ...
    @overload
    async def fc27_prices(self, **params: Unpack[FutggFc27PricesDefaultParams]) -> FutggFc27PricesResponse: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesTextResponseParams]) -> str: ...
    @overload
    async def fc27_recent_changes(self, **params: Unpack[FutggFc27RecentChangesDefaultParams]) -> FutggFc27RecentChangesResponse: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushTextResponseParams]) -> str: ...
    @overload
    async def fc27_rush(self, **params: Unpack[FutggFc27RushDefaultParams]) -> FutggFc27RushResponse: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_categories(self, **params: Unpack[FutggFc27SbcCategoriesDefaultParams]) -> FutggFc27SbcCategoriesResponse: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_sets(self, **params: Unpack[FutggFc27SbcSetsDefaultParams]) -> FutggFc27SbcSetsResponse: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set_by_challenge(self, **params: Unpack[FutggFc27SbcSetByChallengeDefaultParams]) -> FutggFc27SbcSetByChallengeResponse: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set_by_ea(self, **params: Unpack[FutggFc27SbcSetByEaDefaultParams]) -> FutggFc27SbcSetByEaResponse: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetTextResponseParams]) -> str: ...
    @overload
    async def fc27_sbc_set(self, **params: Unpack[FutggFc27SbcSetDefaultParams]) -> FutggFc27SbcSetResponse: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassStreamParams]) -> BinaryIO: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassTextResponseParams]) -> str: ...
    @overload
    async def fc27_season_pass(self, **params: Unpack[FutggFc27SeasonPassDefaultParams]) -> FutggFc27SeasonPassResponse: ...

FutggFc27CampaignSquadsDefaultParams = TypedDict('FutggFc27CampaignSquadsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27CampaignSquadsTextResponseParams = TypedDict('FutggFc27CampaignSquadsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27CampaignSquadsStreamParams = TypedDict('FutggFc27CampaignSquadsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27CatalogDefaultParams = TypedDict('FutggFc27CatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27CatalogTextResponseParams = TypedDict('FutggFc27CatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27CatalogStreamParams = TypedDict('FutggFc27CatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27CheapestByRatingDefaultParams = TypedDict('FutggFc27CheapestByRatingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
}, total=False)

FutggFc27CheapestByRatingTextResponseParams = TypedDict('FutggFc27CheapestByRatingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
}, total=False)

FutggFc27CheapestByRatingStreamParams = TypedDict('FutggFc27CheapestByRatingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
}, total=False)

FutggFc27CheapestPricePerRatingDefaultParams = TypedDict('FutggFc27CheapestPricePerRatingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27CheapestPricePerRatingTextResponseParams = TypedDict('FutggFc27CheapestPricePerRatingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27CheapestPricePerRatingStreamParams = TypedDict('FutggFc27CheapestPricePerRatingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27ChemistryStyleRolesDefaultParams = TypedDict('FutggFc27ChemistryStyleRolesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27ChemistryStyleRolesTextResponseParams = TypedDict('FutggFc27ChemistryStyleRolesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27ChemistryStyleRolesStreamParams = TypedDict('FutggFc27ChemistryStyleRolesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27DefinitionsDefaultParams = TypedDict('FutggFc27DefinitionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
}, total=False)

FutggFc27DefinitionsTextResponseParams = TypedDict('FutggFc27DefinitionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
}, total=False)

FutggFc27DefinitionsStreamParams = TypedDict('FutggFc27DefinitionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
}, total=False)

FutggFc27EvolutionsDefaultParams = TypedDict('FutggFc27EvolutionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'name': NotRequired[str],
    'only_expired': NotRequired[bool],
    'include_cosmetics': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27EvolutionsTextResponseParams = TypedDict('FutggFc27EvolutionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'name': NotRequired[str],
    'only_expired': NotRequired[bool],
    'include_cosmetics': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27EvolutionsStreamParams = TypedDict('FutggFc27EvolutionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'name': NotRequired[str],
    'only_expired': NotRequired[bool],
    'include_cosmetics': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27EvolutionDefaultParams = TypedDict('FutggFc27EvolutionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

FutggFc27EvolutionTextResponseParams = TypedDict('FutggFc27EvolutionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

FutggFc27EvolutionStreamParams = TypedDict('FutggFc27EvolutionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

FutggFc27GgRatingRanksDefaultParams = TypedDict('FutggFc27GgRatingRanksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27GgRatingRanksTextResponseParams = TypedDict('FutggFc27GgRatingRanksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27GgRatingRanksStreamParams = TypedDict('FutggFc27GgRatingRanksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27GgRatingsDefaultParams = TypedDict('FutggFc27GgRatingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27GgRatingsTextResponseParams = TypedDict('FutggFc27GgRatingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27GgRatingsStreamParams = TypedDict('FutggFc27GgRatingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27ManagerFacetsDefaultParams = TypedDict('FutggFc27ManagerFacetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27ManagerFacetsTextResponseParams = TypedDict('FutggFc27ManagerFacetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27ManagerFacetsStreamParams = TypedDict('FutggFc27ManagerFacetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27ManagerLeaguesDefaultParams = TypedDict('FutggFc27ManagerLeaguesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27ManagerLeaguesTextResponseParams = TypedDict('FutggFc27ManagerLeaguesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27ManagerLeaguesStreamParams = TypedDict('FutggFc27ManagerLeaguesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27ManagersDefaultParams = TypedDict('FutggFc27ManagersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'quality': NotRequired[Literal['all', 'bronze', 'silver', 'gold']],
    'extinct': NotRequired[Literal['all', 'only', 'hide']],
    'q': NotRequired[str],
    'nation': NotRequired[int],
    'league': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

FutggFc27ManagersTextResponseParams = TypedDict('FutggFc27ManagersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'quality': NotRequired[Literal['all', 'bronze', 'silver', 'gold']],
    'extinct': NotRequired[Literal['all', 'only', 'hide']],
    'q': NotRequired[str],
    'nation': NotRequired[int],
    'league': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

FutggFc27ManagersStreamParams = TypedDict('FutggFc27ManagersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'quality': NotRequired[Literal['all', 'bronze', 'silver', 'gold']],
    'extinct': NotRequired[Literal['all', 'only', 'hide']],
    'q': NotRequired[str],
    'nation': NotRequired[int],
    'league': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

FutggFc27ManagerDefaultParams = TypedDict('FutggFc27ManagerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

FutggFc27ManagerTextResponseParams = TypedDict('FutggFc27ManagerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

FutggFc27ManagerStreamParams = TypedDict('FutggFc27ManagerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

FutggFc27MiscPricesDefaultParams = TypedDict('FutggFc27MiscPricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'platform': Required[Literal['ps5', 'pc']],
}, total=False)

FutggFc27MiscPricesTextResponseParams = TypedDict('FutggFc27MiscPricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'platform': Required[Literal['ps5', 'pc']],
}, total=False)

FutggFc27MiscPricesStreamParams = TypedDict('FutggFc27MiscPricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'platform': Required[Literal['ps5', 'pc']],
}, total=False)

FutggFc27ObjectiveCategoriesDefaultParams = TypedDict('FutggFc27ObjectiveCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27ObjectiveCategoriesTextResponseParams = TypedDict('FutggFc27ObjectiveCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27ObjectiveCategoriesStreamParams = TypedDict('FutggFc27ObjectiveCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27ObjectiveGroupsDefaultParams = TypedDict('FutggFc27ObjectiveGroupsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['coming-soon', 'foundations', 'seasonal', 'campaigns', 'live-events', 'milestones', 'mastery', 'fc-pro']],
    'no_pagination': NotRequired[bool],
    'hide_expired': NotRequired[bool],
    'include_unreleased': NotRequired[bool],
}, total=False)

FutggFc27ObjectiveGroupsTextResponseParams = TypedDict('FutggFc27ObjectiveGroupsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['coming-soon', 'foundations', 'seasonal', 'campaigns', 'live-events', 'milestones', 'mastery', 'fc-pro']],
    'no_pagination': NotRequired[bool],
    'hide_expired': NotRequired[bool],
    'include_unreleased': NotRequired[bool],
}, total=False)

FutggFc27ObjectiveGroupsStreamParams = TypedDict('FutggFc27ObjectiveGroupsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['coming-soon', 'foundations', 'seasonal', 'campaigns', 'live-events', 'milestones', 'mastery', 'fc-pro']],
    'no_pagination': NotRequired[bool],
    'hide_expired': NotRequired[bool],
    'include_unreleased': NotRequired[bool],
}, total=False)

FutggFc27ObjectiveGroupByEaDefaultParams = TypedDict('FutggFc27ObjectiveGroupByEaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByEaTextResponseParams = TypedDict('FutggFc27ObjectiveGroupByEaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByEaStreamParams = TypedDict('FutggFc27ObjectiveGroupByEaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByObjectiveDefaultParams = TypedDict('FutggFc27ObjectiveGroupByObjectiveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByObjectiveTextResponseParams = TypedDict('FutggFc27ObjectiveGroupByObjectiveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupByObjectiveStreamParams = TypedDict('FutggFc27ObjectiveGroupByObjectiveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

FutggFc27ObjectiveGroupDefaultParams = TypedDict('FutggFc27ObjectiveGroupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

FutggFc27ObjectiveGroupTextResponseParams = TypedDict('FutggFc27ObjectiveGroupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

FutggFc27ObjectiveGroupStreamParams = TypedDict('FutggFc27ObjectiveGroupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

FutggFc27PlayerSortsDefaultParams = TypedDict('FutggFc27PlayerSortsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'platform': NotRequired[Literal['console', 'pc']],
}, total=False)

FutggFc27PlayerSortsTextResponseParams = TypedDict('FutggFc27PlayerSortsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'platform': NotRequired[Literal['console', 'pc']],
}, total=False)

FutggFc27PlayerSortsStreamParams = TypedDict('FutggFc27PlayerSortsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'platform': NotRequired[Literal['console', 'pc']],
}, total=False)

FutggFc27PlayersDefaultParams = TypedDict('FutggFc27PlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
    'page': NotRequired[int],
    'count': NotRequired[int],
    'sorts': NotRequired[Literal['-attribute_acceleration', '-attribute_aggression', '-attribute_agility', '-attribute_balance', '-attribute_ball_control', '-attribute_composure', '-attribute_crossing', '-attribute_curve', '-attribute_defensive_awareness', '-attribute_dribbling', '-attribute_finishing', '-attribute_fk_accuracy', '-attribute_gk_diving', '-attribute_gk_handling', '-attribute_gk_kicking', '-attribute_gk_positioning', '-attribute_gk_reflexes', '-attribute_heading_accuracy', '-attribute_interceptions', '-attribute_jumping', '-attribute_long_passing', '-attribute_long_shots', '-attribute_penalties', '-attribute_positioning', '-attribute_reactions', '-attribute_short_passing', '-attribute_shot_power', '-attribute_sliding_tackle', '-attribute_sprint_speed', '-attribute_stamina', '-attribute_standing_tackle', '-attribute_strength', '-attribute_vision', '-attribute_volleys', '-created_at', '-current_price', '-face_defending', '-face_dribbling', '-face_pace', '-face_passing', '-face_physicality', '-face_shooting', '-gg_rating', '-gk_face_diving', '-gk_face_handling', '-gk_face_kicking', '-gk_face_positioning', '-gk_face_reflexes', '-gk_face_speed', '-grading_score', '-number_of_all_playstyles', '-number_of_playstyles', '-number_of_playstyles_plus', '-overall', '-pc_current_price', '-pos_0_gg_rating', '-pos_10_gg_rating', '-pos_12_gg_rating', '-pos_14_gg_rating', '-pos_16_gg_rating', '-pos_18_gg_rating', '-pos_23_gg_rating', '-pos_25_gg_rating', '-pos_27_gg_rating', '-pos_3_gg_rating', '-pos_5_gg_rating', '-pos_7_gg_rating', '-role_10_gg_rating', '-role_11_gg_rating', '-role_12_gg_rating', '-role_13_gg_rating', '-role_14_gg_rating', '-role_15_gg_rating', '-role_16_gg_rating', '-role_17_gg_rating', '-role_1_gg_rating', '-role_23_gg_rating', '-role_24_gg_rating', '-role_25_gg_rating', '-role_26_gg_rating', '-role_27_gg_rating', '-role_2_gg_rating', '-role_37_gg_rating', '-role_38_gg_rating', '-role_39_gg_rating', '-role_3_gg_rating', '-role_40_gg_rating', '-role_45_gg_rating', '-role_46_gg_rating', '-role_47_gg_rating', '-role_48_gg_rating', '-role_49_gg_rating', '-role_4_gg_rating', '-role_50_gg_rating', '-role_51_gg_rating', '-role_52_gg_rating', '-role_53_gg_rating', '-role_54_gg_rating', '-role_55_gg_rating', '-role_56_gg_rating', '-role_57_gg_rating', '-role_58_gg_rating', '-role_5_gg_rating', '-role_63_gg_rating', '-role_64_gg_rating', '-role_65_gg_rating', '-role_66_gg_rating', '-role_6_gg_rating', '-role_71_gg_rating', '-role_72_gg_rating', '-role_74_gg_rating', '-role_75_gg_rating', '-role_7_gg_rating', '-role_8_gg_rating', '-role_9_gg_rating', '-total_face_stats', '-total_igs', 'attribute_acceleration', 'attribute_aggression', 'attribute_agility', 'attribute_balance', 'attribute_ball_control', 'attribute_composure', 'attribute_crossing', 'attribute_curve', 'attribute_defensive_awareness', 'attribute_dribbling', 'attribute_finishing', 'attribute_fk_accuracy', 'attribute_gk_diving', 'attribute_gk_handling', 'attribute_gk_kicking', 'attribute_gk_positioning', 'attribute_gk_reflexes', 'attribute_heading_accuracy', 'attribute_interceptions', 'attribute_jumping', 'attribute_long_passing', 'attribute_long_shots', 'attribute_penalties', 'attribute_positioning', 'attribute_reactions', 'attribute_short_passing', 'attribute_shot_power', 'attribute_sliding_tackle', 'attribute_sprint_speed', 'attribute_stamina', 'attribute_standing_tackle', 'attribute_strength', 'attribute_vision', 'attribute_volleys', 'created_at', 'current_price', 'face_defending', 'face_dribbling', 'face_pace', 'face_passing', 'face_physicality', 'face_shooting', 'gg_rating', 'gk_face_diving', 'gk_face_handling', 'gk_face_kicking', 'gk_face_positioning', 'gk_face_reflexes', 'gk_face_speed', 'grading_score', 'number_of_all_playstyles', 'number_of_playstyles', 'number_of_playstyles_plus', 'overall', 'pc_current_price', 'pos_0_gg_rating', 'pos_10_gg_rating', 'pos_12_gg_rating', 'pos_14_gg_rating', 'pos_16_gg_rating', 'pos_18_gg_rating', 'pos_23_gg_rating', 'pos_25_gg_rating', 'pos_27_gg_rating', 'pos_3_gg_rating', 'pos_5_gg_rating', 'pos_7_gg_rating', 'role_10_gg_rating', 'role_11_gg_rating', 'role_12_gg_rating', 'role_13_gg_rating', 'role_14_gg_rating', 'role_15_gg_rating', 'role_16_gg_rating', 'role_17_gg_rating', 'role_1_gg_rating', 'role_23_gg_rating', 'role_24_gg_rating', 'role_25_gg_rating', 'role_26_gg_rating', 'role_27_gg_rating', 'role_2_gg_rating', 'role_37_gg_rating', 'role_38_gg_rating', 'role_39_gg_rating', 'role_3_gg_rating', 'role_40_gg_rating', 'role_45_gg_rating', 'role_46_gg_rating', 'role_47_gg_rating', 'role_48_gg_rating', 'role_49_gg_rating', 'role_4_gg_rating', 'role_50_gg_rating', 'role_51_gg_rating', 'role_52_gg_rating', 'role_53_gg_rating', 'role_54_gg_rating', 'role_55_gg_rating', 'role_56_gg_rating', 'role_57_gg_rating', 'role_58_gg_rating', 'role_5_gg_rating', 'role_63_gg_rating', 'role_64_gg_rating', 'role_65_gg_rating', 'role_66_gg_rating', 'role_6_gg_rating', 'role_71_gg_rating', 'role_72_gg_rating', 'role_74_gg_rating', 'role_75_gg_rating', 'role_7_gg_rating', 'role_8_gg_rating', 'role_9_gg_rating', 'total_face_stats', 'total_igs']],
}, total=False)

FutggFc27PlayersTextResponseParams = TypedDict('FutggFc27PlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
    'page': NotRequired[int],
    'count': NotRequired[int],
    'sorts': NotRequired[Literal['-attribute_acceleration', '-attribute_aggression', '-attribute_agility', '-attribute_balance', '-attribute_ball_control', '-attribute_composure', '-attribute_crossing', '-attribute_curve', '-attribute_defensive_awareness', '-attribute_dribbling', '-attribute_finishing', '-attribute_fk_accuracy', '-attribute_gk_diving', '-attribute_gk_handling', '-attribute_gk_kicking', '-attribute_gk_positioning', '-attribute_gk_reflexes', '-attribute_heading_accuracy', '-attribute_interceptions', '-attribute_jumping', '-attribute_long_passing', '-attribute_long_shots', '-attribute_penalties', '-attribute_positioning', '-attribute_reactions', '-attribute_short_passing', '-attribute_shot_power', '-attribute_sliding_tackle', '-attribute_sprint_speed', '-attribute_stamina', '-attribute_standing_tackle', '-attribute_strength', '-attribute_vision', '-attribute_volleys', '-created_at', '-current_price', '-face_defending', '-face_dribbling', '-face_pace', '-face_passing', '-face_physicality', '-face_shooting', '-gg_rating', '-gk_face_diving', '-gk_face_handling', '-gk_face_kicking', '-gk_face_positioning', '-gk_face_reflexes', '-gk_face_speed', '-grading_score', '-number_of_all_playstyles', '-number_of_playstyles', '-number_of_playstyles_plus', '-overall', '-pc_current_price', '-pos_0_gg_rating', '-pos_10_gg_rating', '-pos_12_gg_rating', '-pos_14_gg_rating', '-pos_16_gg_rating', '-pos_18_gg_rating', '-pos_23_gg_rating', '-pos_25_gg_rating', '-pos_27_gg_rating', '-pos_3_gg_rating', '-pos_5_gg_rating', '-pos_7_gg_rating', '-role_10_gg_rating', '-role_11_gg_rating', '-role_12_gg_rating', '-role_13_gg_rating', '-role_14_gg_rating', '-role_15_gg_rating', '-role_16_gg_rating', '-role_17_gg_rating', '-role_1_gg_rating', '-role_23_gg_rating', '-role_24_gg_rating', '-role_25_gg_rating', '-role_26_gg_rating', '-role_27_gg_rating', '-role_2_gg_rating', '-role_37_gg_rating', '-role_38_gg_rating', '-role_39_gg_rating', '-role_3_gg_rating', '-role_40_gg_rating', '-role_45_gg_rating', '-role_46_gg_rating', '-role_47_gg_rating', '-role_48_gg_rating', '-role_49_gg_rating', '-role_4_gg_rating', '-role_50_gg_rating', '-role_51_gg_rating', '-role_52_gg_rating', '-role_53_gg_rating', '-role_54_gg_rating', '-role_55_gg_rating', '-role_56_gg_rating', '-role_57_gg_rating', '-role_58_gg_rating', '-role_5_gg_rating', '-role_63_gg_rating', '-role_64_gg_rating', '-role_65_gg_rating', '-role_66_gg_rating', '-role_6_gg_rating', '-role_71_gg_rating', '-role_72_gg_rating', '-role_74_gg_rating', '-role_75_gg_rating', '-role_7_gg_rating', '-role_8_gg_rating', '-role_9_gg_rating', '-total_face_stats', '-total_igs', 'attribute_acceleration', 'attribute_aggression', 'attribute_agility', 'attribute_balance', 'attribute_ball_control', 'attribute_composure', 'attribute_crossing', 'attribute_curve', 'attribute_defensive_awareness', 'attribute_dribbling', 'attribute_finishing', 'attribute_fk_accuracy', 'attribute_gk_diving', 'attribute_gk_handling', 'attribute_gk_kicking', 'attribute_gk_positioning', 'attribute_gk_reflexes', 'attribute_heading_accuracy', 'attribute_interceptions', 'attribute_jumping', 'attribute_long_passing', 'attribute_long_shots', 'attribute_penalties', 'attribute_positioning', 'attribute_reactions', 'attribute_short_passing', 'attribute_shot_power', 'attribute_sliding_tackle', 'attribute_sprint_speed', 'attribute_stamina', 'attribute_standing_tackle', 'attribute_strength', 'attribute_vision', 'attribute_volleys', 'created_at', 'current_price', 'face_defending', 'face_dribbling', 'face_pace', 'face_passing', 'face_physicality', 'face_shooting', 'gg_rating', 'gk_face_diving', 'gk_face_handling', 'gk_face_kicking', 'gk_face_positioning', 'gk_face_reflexes', 'gk_face_speed', 'grading_score', 'number_of_all_playstyles', 'number_of_playstyles', 'number_of_playstyles_plus', 'overall', 'pc_current_price', 'pos_0_gg_rating', 'pos_10_gg_rating', 'pos_12_gg_rating', 'pos_14_gg_rating', 'pos_16_gg_rating', 'pos_18_gg_rating', 'pos_23_gg_rating', 'pos_25_gg_rating', 'pos_27_gg_rating', 'pos_3_gg_rating', 'pos_5_gg_rating', 'pos_7_gg_rating', 'role_10_gg_rating', 'role_11_gg_rating', 'role_12_gg_rating', 'role_13_gg_rating', 'role_14_gg_rating', 'role_15_gg_rating', 'role_16_gg_rating', 'role_17_gg_rating', 'role_1_gg_rating', 'role_23_gg_rating', 'role_24_gg_rating', 'role_25_gg_rating', 'role_26_gg_rating', 'role_27_gg_rating', 'role_2_gg_rating', 'role_37_gg_rating', 'role_38_gg_rating', 'role_39_gg_rating', 'role_3_gg_rating', 'role_40_gg_rating', 'role_45_gg_rating', 'role_46_gg_rating', 'role_47_gg_rating', 'role_48_gg_rating', 'role_49_gg_rating', 'role_4_gg_rating', 'role_50_gg_rating', 'role_51_gg_rating', 'role_52_gg_rating', 'role_53_gg_rating', 'role_54_gg_rating', 'role_55_gg_rating', 'role_56_gg_rating', 'role_57_gg_rating', 'role_58_gg_rating', 'role_5_gg_rating', 'role_63_gg_rating', 'role_64_gg_rating', 'role_65_gg_rating', 'role_66_gg_rating', 'role_6_gg_rating', 'role_71_gg_rating', 'role_72_gg_rating', 'role_74_gg_rating', 'role_75_gg_rating', 'role_7_gg_rating', 'role_8_gg_rating', 'role_9_gg_rating', 'total_face_stats', 'total_igs']],
}, total=False)

FutggFc27PlayersStreamParams = TypedDict('FutggFc27PlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'nation_id': NotRequired[int],
    'league_id': NotRequired[int],
    'club_id': NotRequired[int],
    'rarity_id': NotRequired[int],
    'rarity_squad_id': NotRequired[list[int]],
    'excluded_rarity_squad_id': NotRequired[list[int]],
    'positions': NotRequired[list[Literal[0, 3, 5, 7, 10, 12, 14, 16, 18, 23, 25, 27]]],
    'foot': NotRequired[list[Literal[1, 2]]],
    'gender': NotRequired[list[Literal[1, 2]]],
    'body_types': NotRequired[list[Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]],
    'accelerate_types': NotRequired[list[Literal[1, 2, 3]]],
    'name': NotRequired[str],
    'skill_moves': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'weak_foot': NotRequired[list[Literal[1, 2, 3, 4, 5]]],
    'holographic_type': NotRequired[list[Literal[1, 2]]],
    'show_holographics': NotRequired[Literal['true', 'only']],
    'overall__gte': NotRequired[int],
    'overall__lte': NotRequired[int],
    'grading_score__gte': NotRequired[int],
    'grading_score__lte': NotRequired[int],
    'price__gte': NotRequired[int],
    'price__lte': NotRequired[int],
    'number_of_positions__gte': NotRequired[int],
    'number_of_positions__lte': NotRequired[int],
    'playstyles_count__gte': NotRequired[int],
    'playstyles_count__lte': NotRequired[int],
    'playstyles_plus_count__gte': NotRequired[int],
    'playstyles_plus_count__lte': NotRequired[int],
    'role_plus_count__gte': NotRequired[int],
    'role_plus_count__lte': NotRequired[int],
    'role_plus_plus_count__gte': NotRequired[int],
    'role_plus_plus_count__lte': NotRequired[int],
    'pc_price__gte': NotRequired[int],
    'pc_price__lte': NotRequired[int],
    'page': NotRequired[int],
    'count': NotRequired[int],
    'sorts': NotRequired[Literal['-attribute_acceleration', '-attribute_aggression', '-attribute_agility', '-attribute_balance', '-attribute_ball_control', '-attribute_composure', '-attribute_crossing', '-attribute_curve', '-attribute_defensive_awareness', '-attribute_dribbling', '-attribute_finishing', '-attribute_fk_accuracy', '-attribute_gk_diving', '-attribute_gk_handling', '-attribute_gk_kicking', '-attribute_gk_positioning', '-attribute_gk_reflexes', '-attribute_heading_accuracy', '-attribute_interceptions', '-attribute_jumping', '-attribute_long_passing', '-attribute_long_shots', '-attribute_penalties', '-attribute_positioning', '-attribute_reactions', '-attribute_short_passing', '-attribute_shot_power', '-attribute_sliding_tackle', '-attribute_sprint_speed', '-attribute_stamina', '-attribute_standing_tackle', '-attribute_strength', '-attribute_vision', '-attribute_volleys', '-created_at', '-current_price', '-face_defending', '-face_dribbling', '-face_pace', '-face_passing', '-face_physicality', '-face_shooting', '-gg_rating', '-gk_face_diving', '-gk_face_handling', '-gk_face_kicking', '-gk_face_positioning', '-gk_face_reflexes', '-gk_face_speed', '-grading_score', '-number_of_all_playstyles', '-number_of_playstyles', '-number_of_playstyles_plus', '-overall', '-pc_current_price', '-pos_0_gg_rating', '-pos_10_gg_rating', '-pos_12_gg_rating', '-pos_14_gg_rating', '-pos_16_gg_rating', '-pos_18_gg_rating', '-pos_23_gg_rating', '-pos_25_gg_rating', '-pos_27_gg_rating', '-pos_3_gg_rating', '-pos_5_gg_rating', '-pos_7_gg_rating', '-role_10_gg_rating', '-role_11_gg_rating', '-role_12_gg_rating', '-role_13_gg_rating', '-role_14_gg_rating', '-role_15_gg_rating', '-role_16_gg_rating', '-role_17_gg_rating', '-role_1_gg_rating', '-role_23_gg_rating', '-role_24_gg_rating', '-role_25_gg_rating', '-role_26_gg_rating', '-role_27_gg_rating', '-role_2_gg_rating', '-role_37_gg_rating', '-role_38_gg_rating', '-role_39_gg_rating', '-role_3_gg_rating', '-role_40_gg_rating', '-role_45_gg_rating', '-role_46_gg_rating', '-role_47_gg_rating', '-role_48_gg_rating', '-role_49_gg_rating', '-role_4_gg_rating', '-role_50_gg_rating', '-role_51_gg_rating', '-role_52_gg_rating', '-role_53_gg_rating', '-role_54_gg_rating', '-role_55_gg_rating', '-role_56_gg_rating', '-role_57_gg_rating', '-role_58_gg_rating', '-role_5_gg_rating', '-role_63_gg_rating', '-role_64_gg_rating', '-role_65_gg_rating', '-role_66_gg_rating', '-role_6_gg_rating', '-role_71_gg_rating', '-role_72_gg_rating', '-role_74_gg_rating', '-role_75_gg_rating', '-role_7_gg_rating', '-role_8_gg_rating', '-role_9_gg_rating', '-total_face_stats', '-total_igs', 'attribute_acceleration', 'attribute_aggression', 'attribute_agility', 'attribute_balance', 'attribute_ball_control', 'attribute_composure', 'attribute_crossing', 'attribute_curve', 'attribute_defensive_awareness', 'attribute_dribbling', 'attribute_finishing', 'attribute_fk_accuracy', 'attribute_gk_diving', 'attribute_gk_handling', 'attribute_gk_kicking', 'attribute_gk_positioning', 'attribute_gk_reflexes', 'attribute_heading_accuracy', 'attribute_interceptions', 'attribute_jumping', 'attribute_long_passing', 'attribute_long_shots', 'attribute_penalties', 'attribute_positioning', 'attribute_reactions', 'attribute_short_passing', 'attribute_shot_power', 'attribute_sliding_tackle', 'attribute_sprint_speed', 'attribute_stamina', 'attribute_standing_tackle', 'attribute_strength', 'attribute_vision', 'attribute_volleys', 'created_at', 'current_price', 'face_defending', 'face_dribbling', 'face_pace', 'face_passing', 'face_physicality', 'face_shooting', 'gg_rating', 'gk_face_diving', 'gk_face_handling', 'gk_face_kicking', 'gk_face_positioning', 'gk_face_reflexes', 'gk_face_speed', 'grading_score', 'number_of_all_playstyles', 'number_of_playstyles', 'number_of_playstyles_plus', 'overall', 'pc_current_price', 'pos_0_gg_rating', 'pos_10_gg_rating', 'pos_12_gg_rating', 'pos_14_gg_rating', 'pos_16_gg_rating', 'pos_18_gg_rating', 'pos_23_gg_rating', 'pos_25_gg_rating', 'pos_27_gg_rating', 'pos_3_gg_rating', 'pos_5_gg_rating', 'pos_7_gg_rating', 'role_10_gg_rating', 'role_11_gg_rating', 'role_12_gg_rating', 'role_13_gg_rating', 'role_14_gg_rating', 'role_15_gg_rating', 'role_16_gg_rating', 'role_17_gg_rating', 'role_1_gg_rating', 'role_23_gg_rating', 'role_24_gg_rating', 'role_25_gg_rating', 'role_26_gg_rating', 'role_27_gg_rating', 'role_2_gg_rating', 'role_37_gg_rating', 'role_38_gg_rating', 'role_39_gg_rating', 'role_3_gg_rating', 'role_40_gg_rating', 'role_45_gg_rating', 'role_46_gg_rating', 'role_47_gg_rating', 'role_48_gg_rating', 'role_49_gg_rating', 'role_4_gg_rating', 'role_50_gg_rating', 'role_51_gg_rating', 'role_52_gg_rating', 'role_53_gg_rating', 'role_54_gg_rating', 'role_55_gg_rating', 'role_56_gg_rating', 'role_57_gg_rating', 'role_58_gg_rating', 'role_5_gg_rating', 'role_63_gg_rating', 'role_64_gg_rating', 'role_65_gg_rating', 'role_66_gg_rating', 'role_6_gg_rating', 'role_71_gg_rating', 'role_72_gg_rating', 'role_74_gg_rating', 'role_75_gg_rating', 'role_7_gg_rating', 'role_8_gg_rating', 'role_9_gg_rating', 'total_face_stats', 'total_igs']],
}, total=False)

FutggFc27PriceIndexDefaultParams = TypedDict('FutggFc27PriceIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27PriceIndexTextResponseParams = TypedDict('FutggFc27PriceIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27PriceIndexStreamParams = TypedDict('FutggFc27PriceIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27PriceRangeChangesDefaultParams = TypedDict('FutggFc27PriceRangeChangesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'extinct': NotRequired[Literal['yes']],
    'before': NotRequired[int],
}, total=False)

FutggFc27PriceRangeChangesTextResponseParams = TypedDict('FutggFc27PriceRangeChangesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'extinct': NotRequired[Literal['yes']],
    'before': NotRequired[int],
}, total=False)

FutggFc27PriceRangeChangesStreamParams = TypedDict('FutggFc27PriceRangeChangesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'platform': NotRequired[Literal['ps5', 'pc']],
    'extinct': NotRequired[Literal['yes']],
    'before': NotRequired[int],
}, total=False)

FutggFc27PricesDefaultParams = TypedDict('FutggFc27PricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'dataset': NotRequired[Literal['player-prices-ps5', 'player-prices-pc', 'player-prices-ps5-dyn', 'player-prices-pc-dyn']],
}, total=False)

FutggFc27PricesTextResponseParams = TypedDict('FutggFc27PricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'dataset': NotRequired[Literal['player-prices-ps5', 'player-prices-pc', 'player-prices-ps5-dyn', 'player-prices-pc-dyn']],
}, total=False)

FutggFc27PricesStreamParams = TypedDict('FutggFc27PricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'dataset': NotRequired[Literal['player-prices-ps5', 'player-prices-pc', 'player-prices-ps5-dyn', 'player-prices-pc-dyn']],
}, total=False)

FutggFc27RecentChangesDefaultParams = TypedDict('FutggFc27RecentChangesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

FutggFc27RecentChangesTextResponseParams = TypedDict('FutggFc27RecentChangesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

FutggFc27RecentChangesStreamParams = TypedDict('FutggFc27RecentChangesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

FutggFc27RushDefaultParams = TypedDict('FutggFc27RushDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27RushTextResponseParams = TypedDict('FutggFc27RushTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27RushStreamParams = TypedDict('FutggFc27RushStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27SbcCategoriesDefaultParams = TypedDict('FutggFc27SbcCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27SbcCategoriesTextResponseParams = TypedDict('FutggFc27SbcCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27SbcCategoriesStreamParams = TypedDict('FutggFc27SbcCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FutggFc27SbcSetsDefaultParams = TypedDict('FutggFc27SbcSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['players', 'upgrades', 'challenges', 'foundations']],
    'search': NotRequired[str],
    'expired_only': NotRequired[bool],
    'expiring_soon': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27SbcSetsTextResponseParams = TypedDict('FutggFc27SbcSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['players', 'upgrades', 'challenges', 'foundations']],
    'search': NotRequired[str],
    'expired_only': NotRequired[bool],
    'expiring_soon': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27SbcSetsStreamParams = TypedDict('FutggFc27SbcSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category_slug': NotRequired[Literal['players', 'upgrades', 'challenges', 'foundations']],
    'search': NotRequired[str],
    'expired_only': NotRequired[bool],
    'expiring_soon': NotRequired[bool],
    'no_pagination': NotRequired[bool],
}, total=False)

FutggFc27SbcSetByChallengeDefaultParams = TypedDict('FutggFc27SbcSetByChallengeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByChallengeTextResponseParams = TypedDict('FutggFc27SbcSetByChallengeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByChallengeStreamParams = TypedDict('FutggFc27SbcSetByChallengeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByEaDefaultParams = TypedDict('FutggFc27SbcSetByEaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByEaTextResponseParams = TypedDict('FutggFc27SbcSetByEaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetByEaStreamParams = TypedDict('FutggFc27SbcSetByEaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

FutggFc27SbcSetDefaultParams = TypedDict('FutggFc27SbcSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

FutggFc27SbcSetTextResponseParams = TypedDict('FutggFc27SbcSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

FutggFc27SbcSetStreamParams = TypedDict('FutggFc27SbcSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

FutggFc27SeasonPassDefaultParams = TypedDict('FutggFc27SeasonPassDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FutggFc27SeasonPassTextResponseParams = TypedDict('FutggFc27SeasonPassTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FutggFc27SeasonPassStreamParams = TypedDict('FutggFc27SeasonPassStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
