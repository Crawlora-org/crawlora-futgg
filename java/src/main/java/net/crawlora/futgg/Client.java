package net.crawlora.futgg;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the FUT.GG endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 33;
    public static final List<String> OPERATION_IDS = List.of(
            "futgg-fc27-campaign-squads",
            "futgg-fc27-catalog",
            "futgg-fc27-cheapest-by-rating",
            "futgg-fc27-cheapest-price-per-rating",
            "futgg-fc27-chemistry-style-roles",
            "futgg-fc27-definitions",
            "futgg-fc27-evolution",
            "futgg-fc27-evolutions",
            "futgg-fc27-gg-rating-ranks",
            "futgg-fc27-gg-ratings",
            "futgg-fc27-manager",
            "futgg-fc27-manager-facets",
            "futgg-fc27-manager-leagues",
            "futgg-fc27-managers",
            "futgg-fc27-misc-prices",
            "futgg-fc27-objective-categories",
            "futgg-fc27-objective-group",
            "futgg-fc27-objective-group-by-ea",
            "futgg-fc27-objective-group-by-objective",
            "futgg-fc27-objective-groups",
            "futgg-fc27-player-sorts",
            "futgg-fc27-players",
            "futgg-fc27-price-index",
            "futgg-fc27-price-range-changes",
            "futgg-fc27-prices",
            "futgg-fc27-recent-changes",
            "futgg-fc27-rush",
            "futgg-fc27-sbc-categories",
            "futgg-fc27-sbc-set",
            "futgg-fc27-sbc-set-by-challenge",
            "futgg-fc27-sbc-set-by-ea",
            "futgg-fc27-sbc-sets",
            "futgg-fc27-season-pass"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("futgg-fc27-campaign-squads", new Operation("futgg-fc27-campaign-squads", "GET", "/futgg/fc27/campaign-squads", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-catalog", new Operation("futgg-fc27-catalog", "GET", "/futgg/fc27/catalog", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-cheapest-by-rating", new Operation("futgg-fc27-cheapest-by-rating", "GET", "/futgg/fc27/cheapest-by-rating", Map.ofEntries(Map.entry("platform", new Param("platform", "query", false, "string", List.of("ps5", "pc"), "csv")), Map.entry("nation_id", new Param("nation_id", "query", false, "integer", List.of(), "csv")), Map.entry("league_id", new Param("league_id", "query", false, "integer", List.of(), "csv")), Map.entry("club_id", new Param("club_id", "query", false, "integer", List.of(), "csv")), Map.entry("rarity_id", new Param("rarity_id", "query", false, "integer", List.of(), "csv")), Map.entry("rarity_squad_id", new Param("rarity_squad_id", "query", false, "array", List.of(), "csv")), Map.entry("excluded_rarity_squad_id", new Param("excluded_rarity_squad_id", "query", false, "array", List.of(), "csv")), Map.entry("positions", new Param("positions", "query", false, "array", List.of("0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"), "csv")), Map.entry("foot", new Param("foot", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("gender", new Param("gender", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("body_types", new Param("body_types", "query", false, "array", List.of("1", "2", "3", "4", "5", "6", "7", "8", "9", "10"), "csv")), Map.entry("accelerate_types", new Param("accelerate_types", "query", false, "array", List.of("1", "2", "3"), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("skill_moves", new Param("skill_moves", "query", false, "array", List.of("1", "2", "3", "4", "5"), "csv")), Map.entry("weak_foot", new Param("weak_foot", "query", false, "array", List.of("1", "2", "3", "4", "5"), "csv")), Map.entry("holographic_type", new Param("holographic_type", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("show_holographics", new Param("show_holographics", "query", false, "string", List.of("true", "only"), "csv")), Map.entry("overall__gte", new Param("overall__gte", "query", false, "integer", List.of(), "csv")), Map.entry("overall__lte", new Param("overall__lte", "query", false, "integer", List.of(), "csv")), Map.entry("grading_score__gte", new Param("grading_score__gte", "query", false, "integer", List.of(), "csv")), Map.entry("grading_score__lte", new Param("grading_score__lte", "query", false, "integer", List.of(), "csv")), Map.entry("price__gte", new Param("price__gte", "query", false, "integer", List.of(), "csv")), Map.entry("price__lte", new Param("price__lte", "query", false, "integer", List.of(), "csv")), Map.entry("number_of_positions__gte", new Param("number_of_positions__gte", "query", false, "integer", List.of(), "csv")), Map.entry("number_of_positions__lte", new Param("number_of_positions__lte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_count__gte", new Param("playstyles_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_count__lte", new Param("playstyles_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_plus_count__gte", new Param("playstyles_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_plus_count__lte", new Param("playstyles_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_count__gte", new Param("role_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_count__lte", new Param("role_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_plus_count__gte", new Param("role_plus_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_plus_count__lte", new Param("role_plus_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("pc_price__gte", new Param("pc_price__gte", "query", false, "integer", List.of(), "csv")), Map.entry("pc_price__lte", new Param("pc_price__lte", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-cheapest-price-per-rating", new Operation("futgg-fc27-cheapest-price-per-rating", "GET", "/futgg/fc27/cheapest-price-per-rating", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-chemistry-style-roles", new Operation("futgg-fc27-chemistry-style-roles", "GET", "/futgg/fc27/chemistry-style-roles", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-definitions", new Operation("futgg-fc27-definitions", "GET", "/futgg/fc27/definitions", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-evolutions", new Operation("futgg-fc27-evolutions", "GET", "/futgg/fc27/evolutions", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("only_expired", new Param("only_expired", "query", false, "boolean", List.of(), "csv")), Map.entry("include_cosmetics", new Param("include_cosmetics", "query", false, "boolean", List.of(), "csv")), Map.entry("no_pagination", new Param("no_pagination", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-evolution", new Operation("futgg-fc27-evolution", "GET", "/futgg/fc27/evolutions/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-gg-rating-ranks", new Operation("futgg-fc27-gg-rating-ranks", "GET", "/futgg/fc27/gg-rating-ranks", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-gg-ratings", new Operation("futgg-fc27-gg-ratings", "GET", "/futgg/fc27/gg-ratings", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-manager-facets", new Operation("futgg-fc27-manager-facets", "GET", "/futgg/fc27/manager-facets", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-manager-leagues", new Operation("futgg-fc27-manager-leagues", "GET", "/futgg/fc27/manager-leagues", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-managers", new Operation("futgg-fc27-managers", "GET", "/futgg/fc27/managers", Map.ofEntries(Map.entry("platform", new Param("platform", "query", false, "string", List.of("ps5", "pc"), "csv")), Map.entry("quality", new Param("quality", "query", false, "string", List.of("all", "bronze", "silver", "gold"), "csv")), Map.entry("extinct", new Param("extinct", "query", false, "string", List.of("all", "only", "hide"), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("nation", new Param("nation", "query", false, "integer", List.of(), "csv")), Map.entry("league", new Param("league", "query", false, "integer", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "integer", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-manager", new Operation("futgg-fc27-manager", "GET", "/futgg/fc27/managers/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-misc-prices", new Operation("futgg-fc27-misc-prices", "GET", "/futgg/fc27/misc-prices", Map.ofEntries(Map.entry("platform", new Param("platform", "query", true, "string", List.of("ps5", "pc"), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-objective-categories", new Operation("futgg-fc27-objective-categories", "GET", "/futgg/fc27/objective-categories", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-objective-groups", new Operation("futgg-fc27-objective-groups", "GET", "/futgg/fc27/objectives", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("category_slug", new Param("category_slug", "query", false, "string", List.of("coming-soon", "foundations", "seasonal", "campaigns", "live-events", "milestones", "mastery", "fc-pro"), "csv")), Map.entry("no_pagination", new Param("no_pagination", "query", false, "boolean", List.of(), "csv")), Map.entry("hide_expired", new Param("hide_expired", "query", false, "boolean", List.of(), "csv")), Map.entry("include_unreleased", new Param("include_unreleased", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-objective-group-by-ea", new Operation("futgg-fc27-objective-group-by-ea", "GET", "/futgg/fc27/objectives/by-ea/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-objective-group-by-objective", new Operation("futgg-fc27-objective-group-by-objective", "GET", "/futgg/fc27/objectives/by-objective/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-objective-group", new Operation("futgg-fc27-objective-group", "GET", "/futgg/fc27/objectives/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-player-sorts", new Operation("futgg-fc27-player-sorts", "GET", "/futgg/fc27/player-sorts", Map.ofEntries(Map.entry("platform", new Param("platform", "query", false, "string", List.of("console", "pc"), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-players", new Operation("futgg-fc27-players", "GET", "/futgg/fc27/players", Map.ofEntries(Map.entry("nation_id", new Param("nation_id", "query", false, "integer", List.of(), "csv")), Map.entry("league_id", new Param("league_id", "query", false, "integer", List.of(), "csv")), Map.entry("club_id", new Param("club_id", "query", false, "integer", List.of(), "csv")), Map.entry("rarity_id", new Param("rarity_id", "query", false, "integer", List.of(), "csv")), Map.entry("rarity_squad_id", new Param("rarity_squad_id", "query", false, "array", List.of(), "csv")), Map.entry("excluded_rarity_squad_id", new Param("excluded_rarity_squad_id", "query", false, "array", List.of(), "csv")), Map.entry("positions", new Param("positions", "query", false, "array", List.of("0", "3", "5", "7", "10", "12", "14", "16", "18", "23", "25", "27"), "csv")), Map.entry("foot", new Param("foot", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("gender", new Param("gender", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("body_types", new Param("body_types", "query", false, "array", List.of("1", "2", "3", "4", "5", "6", "7", "8", "9", "10"), "csv")), Map.entry("accelerate_types", new Param("accelerate_types", "query", false, "array", List.of("1", "2", "3"), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("skill_moves", new Param("skill_moves", "query", false, "array", List.of("1", "2", "3", "4", "5"), "csv")), Map.entry("weak_foot", new Param("weak_foot", "query", false, "array", List.of("1", "2", "3", "4", "5"), "csv")), Map.entry("holographic_type", new Param("holographic_type", "query", false, "array", List.of("1", "2"), "csv")), Map.entry("show_holographics", new Param("show_holographics", "query", false, "string", List.of("true", "only"), "csv")), Map.entry("overall__gte", new Param("overall__gte", "query", false, "integer", List.of(), "csv")), Map.entry("overall__lte", new Param("overall__lte", "query", false, "integer", List.of(), "csv")), Map.entry("grading_score__gte", new Param("grading_score__gte", "query", false, "integer", List.of(), "csv")), Map.entry("grading_score__lte", new Param("grading_score__lte", "query", false, "integer", List.of(), "csv")), Map.entry("price__gte", new Param("price__gte", "query", false, "integer", List.of(), "csv")), Map.entry("price__lte", new Param("price__lte", "query", false, "integer", List.of(), "csv")), Map.entry("number_of_positions__gte", new Param("number_of_positions__gte", "query", false, "integer", List.of(), "csv")), Map.entry("number_of_positions__lte", new Param("number_of_positions__lte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_count__gte", new Param("playstyles_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_count__lte", new Param("playstyles_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_plus_count__gte", new Param("playstyles_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("playstyles_plus_count__lte", new Param("playstyles_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_count__gte", new Param("role_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_count__lte", new Param("role_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_plus_count__gte", new Param("role_plus_plus_count__gte", "query", false, "integer", List.of(), "csv")), Map.entry("role_plus_plus_count__lte", new Param("role_plus_plus_count__lte", "query", false, "integer", List.of(), "csv")), Map.entry("pc_price__gte", new Param("pc_price__gte", "query", false, "integer", List.of(), "csv")), Map.entry("pc_price__lte", new Param("pc_price__lte", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("sorts", new Param("sorts", "query", false, "string", List.of("-attribute_acceleration", "-attribute_aggression", "-attribute_agility", "-attribute_balance", "-attribute_ball_control", "-attribute_composure", "-attribute_crossing", "-attribute_curve", "-attribute_defensive_awareness", "-attribute_dribbling", "-attribute_finishing", "-attribute_fk_accuracy", "-attribute_gk_diving", "-attribute_gk_handling", "-attribute_gk_kicking", "-attribute_gk_positioning", "-attribute_gk_reflexes", "-attribute_heading_accuracy", "-attribute_interceptions", "-attribute_jumping", "-attribute_long_passing", "-attribute_long_shots", "-attribute_penalties", "-attribute_positioning", "-attribute_reactions", "-attribute_short_passing", "-attribute_shot_power", "-attribute_sliding_tackle", "-attribute_sprint_speed", "-attribute_stamina", "-attribute_standing_tackle", "-attribute_strength", "-attribute_vision", "-attribute_volleys", "-created_at", "-current_price", "-face_defending", "-face_dribbling", "-face_pace", "-face_passing", "-face_physicality", "-face_shooting", "-gg_rating", "-gk_face_diving", "-gk_face_handling", "-gk_face_kicking", "-gk_face_positioning", "-gk_face_reflexes", "-gk_face_speed", "-grading_score", "-number_of_all_playstyles", "-number_of_playstyles", "-number_of_playstyles_plus", "-overall", "-pc_current_price", "-pos_0_gg_rating", "-pos_10_gg_rating", "-pos_12_gg_rating", "-pos_14_gg_rating", "-pos_16_gg_rating", "-pos_18_gg_rating", "-pos_23_gg_rating", "-pos_25_gg_rating", "-pos_27_gg_rating", "-pos_3_gg_rating", "-pos_5_gg_rating", "-pos_7_gg_rating", "-role_10_gg_rating", "-role_11_gg_rating", "-role_12_gg_rating", "-role_13_gg_rating", "-role_14_gg_rating", "-role_15_gg_rating", "-role_16_gg_rating", "-role_17_gg_rating", "-role_1_gg_rating", "-role_23_gg_rating", "-role_24_gg_rating", "-role_25_gg_rating", "-role_26_gg_rating", "-role_27_gg_rating", "-role_2_gg_rating", "-role_37_gg_rating", "-role_38_gg_rating", "-role_39_gg_rating", "-role_3_gg_rating", "-role_40_gg_rating", "-role_45_gg_rating", "-role_46_gg_rating", "-role_47_gg_rating", "-role_48_gg_rating", "-role_49_gg_rating", "-role_4_gg_rating", "-role_50_gg_rating", "-role_51_gg_rating", "-role_52_gg_rating", "-role_53_gg_rating", "-role_54_gg_rating", "-role_55_gg_rating", "-role_56_gg_rating", "-role_57_gg_rating", "-role_58_gg_rating", "-role_5_gg_rating", "-role_63_gg_rating", "-role_64_gg_rating", "-role_65_gg_rating", "-role_66_gg_rating", "-role_6_gg_rating", "-role_71_gg_rating", "-role_72_gg_rating", "-role_74_gg_rating", "-role_75_gg_rating", "-role_7_gg_rating", "-role_8_gg_rating", "-role_9_gg_rating", "-total_face_stats", "-total_igs", "attribute_acceleration", "attribute_aggression", "attribute_agility", "attribute_balance", "attribute_ball_control", "attribute_composure", "attribute_crossing", "attribute_curve", "attribute_defensive_awareness", "attribute_dribbling", "attribute_finishing", "attribute_fk_accuracy", "attribute_gk_diving", "attribute_gk_handling", "attribute_gk_kicking", "attribute_gk_positioning", "attribute_gk_reflexes", "attribute_heading_accuracy", "attribute_interceptions", "attribute_jumping", "attribute_long_passing", "attribute_long_shots", "attribute_penalties", "attribute_positioning", "attribute_reactions", "attribute_short_passing", "attribute_shot_power", "attribute_sliding_tackle", "attribute_sprint_speed", "attribute_stamina", "attribute_standing_tackle", "attribute_strength", "attribute_vision", "attribute_volleys", "created_at", "current_price", "face_defending", "face_dribbling", "face_pace", "face_passing", "face_physicality", "face_shooting", "gg_rating", "gk_face_diving", "gk_face_handling", "gk_face_kicking", "gk_face_positioning", "gk_face_reflexes", "gk_face_speed", "grading_score", "number_of_all_playstyles", "number_of_playstyles", "number_of_playstyles_plus", "overall", "pc_current_price", "pos_0_gg_rating", "pos_10_gg_rating", "pos_12_gg_rating", "pos_14_gg_rating", "pos_16_gg_rating", "pos_18_gg_rating", "pos_23_gg_rating", "pos_25_gg_rating", "pos_27_gg_rating", "pos_3_gg_rating", "pos_5_gg_rating", "pos_7_gg_rating", "role_10_gg_rating", "role_11_gg_rating", "role_12_gg_rating", "role_13_gg_rating", "role_14_gg_rating", "role_15_gg_rating", "role_16_gg_rating", "role_17_gg_rating", "role_1_gg_rating", "role_23_gg_rating", "role_24_gg_rating", "role_25_gg_rating", "role_26_gg_rating", "role_27_gg_rating", "role_2_gg_rating", "role_37_gg_rating", "role_38_gg_rating", "role_39_gg_rating", "role_3_gg_rating", "role_40_gg_rating", "role_45_gg_rating", "role_46_gg_rating", "role_47_gg_rating", "role_48_gg_rating", "role_49_gg_rating", "role_4_gg_rating", "role_50_gg_rating", "role_51_gg_rating", "role_52_gg_rating", "role_53_gg_rating", "role_54_gg_rating", "role_55_gg_rating", "role_56_gg_rating", "role_57_gg_rating", "role_58_gg_rating", "role_5_gg_rating", "role_63_gg_rating", "role_64_gg_rating", "role_65_gg_rating", "role_66_gg_rating", "role_6_gg_rating", "role_71_gg_rating", "role_72_gg_rating", "role_74_gg_rating", "role_75_gg_rating", "role_7_gg_rating", "role_8_gg_rating", "role_9_gg_rating", "total_face_stats", "total_igs"), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-price-index", new Operation("futgg-fc27-price-index", "GET", "/futgg/fc27/price-index", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-price-range-changes", new Operation("futgg-fc27-price-range-changes", "GET", "/futgg/fc27/price-range-changes", Map.ofEntries(Map.entry("platform", new Param("platform", "query", false, "string", List.of("ps5", "pc"), "csv")), Map.entry("extinct", new Param("extinct", "query", false, "string", List.of("yes"), "csv")), Map.entry("before", new Param("before", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-prices", new Operation("futgg-fc27-prices", "GET", "/futgg/fc27/prices", Map.ofEntries(Map.entry("dataset", new Param("dataset", "query", false, "string", List.of("player-prices-ps5", "player-prices-pc", "player-prices-ps5-dyn", "player-prices-pc-dyn"), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-recent-changes", new Operation("futgg-fc27-recent-changes", "GET", "/futgg/fc27/recent-changes", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-rush", new Operation("futgg-fc27-rush", "GET", "/futgg/fc27/rush", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-sbc-categories", new Operation("futgg-fc27-sbc-categories", "GET", "/futgg/fc27/sbc/categories", Map.of(), List.of("application/json")));
        operations.put("futgg-fc27-sbc-sets", new Operation("futgg-fc27-sbc-sets", "GET", "/futgg/fc27/sbc/sets", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("category_slug", new Param("category_slug", "query", false, "string", List.of("players", "upgrades", "challenges", "foundations"), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv")), Map.entry("expired_only", new Param("expired_only", "query", false, "boolean", List.of(), "csv")), Map.entry("expiring_soon", new Param("expiring_soon", "query", false, "boolean", List.of(), "csv")), Map.entry("no_pagination", new Param("no_pagination", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-sbc-set-by-challenge", new Operation("futgg-fc27-sbc-set-by-challenge", "GET", "/futgg/fc27/sbc/sets/by-challenge/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-sbc-set-by-ea", new Operation("futgg-fc27-sbc-set-by-ea", "GET", "/futgg/fc27/sbc/sets/by-ea/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-sbc-set", new Operation("futgg-fc27-sbc-set", "GET", "/futgg/fc27/sbc/sets/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("futgg-fc27-season-pass", new Operation("futgg-fc27-season-pass", "GET", "/futgg/fc27/season-pass", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown FUT.GG operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object fc27CampaignSquads(Map<String, ?> params) { return request("futgg-fc27-campaign-squads", params); }
    public Object fc27Catalog(Map<String, ?> params) { return request("futgg-fc27-catalog", params); }
    public Object fc27CheapestByRating(Map<String, ?> params) { return request("futgg-fc27-cheapest-by-rating", params); }
    public Object fc27CheapestPricePerRating(Map<String, ?> params) { return request("futgg-fc27-cheapest-price-per-rating", params); }
    public Object fc27ChemistryStyleRoles(Map<String, ?> params) { return request("futgg-fc27-chemistry-style-roles", params); }
    public Object fc27Definitions(Map<String, ?> params) { return request("futgg-fc27-definitions", params); }
    public Object fc27Evolutions(Map<String, ?> params) { return request("futgg-fc27-evolutions", params); }
    public Object fc27Evolution(Map<String, ?> params) { return request("futgg-fc27-evolution", params); }
    public Object fc27GgRatingRanks(Map<String, ?> params) { return request("futgg-fc27-gg-rating-ranks", params); }
    public Object fc27GgRatings(Map<String, ?> params) { return request("futgg-fc27-gg-ratings", params); }
    public Object fc27ManagerFacets(Map<String, ?> params) { return request("futgg-fc27-manager-facets", params); }
    public Object fc27ManagerLeagues(Map<String, ?> params) { return request("futgg-fc27-manager-leagues", params); }
    public Object fc27Managers(Map<String, ?> params) { return request("futgg-fc27-managers", params); }
    public Object fc27Manager(Map<String, ?> params) { return request("futgg-fc27-manager", params); }
    public Object fc27MiscPrices(Map<String, ?> params) { return request("futgg-fc27-misc-prices", params); }
    public Object fc27ObjectiveCategories(Map<String, ?> params) { return request("futgg-fc27-objective-categories", params); }
    public Object fc27ObjectiveGroups(Map<String, ?> params) { return request("futgg-fc27-objective-groups", params); }
    public Object fc27ObjectiveGroupByEa(Map<String, ?> params) { return request("futgg-fc27-objective-group-by-ea", params); }
    public Object fc27ObjectiveGroupByObjective(Map<String, ?> params) { return request("futgg-fc27-objective-group-by-objective", params); }
    public Object fc27ObjectiveGroup(Map<String, ?> params) { return request("futgg-fc27-objective-group", params); }
    public Object fc27PlayerSorts(Map<String, ?> params) { return request("futgg-fc27-player-sorts", params); }
    public Object fc27Players(Map<String, ?> params) { return request("futgg-fc27-players", params); }
    public Object fc27PriceIndex(Map<String, ?> params) { return request("futgg-fc27-price-index", params); }
    public Object fc27PriceRangeChanges(Map<String, ?> params) { return request("futgg-fc27-price-range-changes", params); }
    public Object fc27Prices(Map<String, ?> params) { return request("futgg-fc27-prices", params); }
    public Object fc27RecentChanges(Map<String, ?> params) { return request("futgg-fc27-recent-changes", params); }
    public Object fc27Rush(Map<String, ?> params) { return request("futgg-fc27-rush", params); }
    public Object fc27SbcCategories(Map<String, ?> params) { return request("futgg-fc27-sbc-categories", params); }
    public Object fc27SbcSets(Map<String, ?> params) { return request("futgg-fc27-sbc-sets", params); }
    public Object fc27SbcSetByChallenge(Map<String, ?> params) { return request("futgg-fc27-sbc-set-by-challenge", params); }
    public Object fc27SbcSetByEa(Map<String, ?> params) { return request("futgg-fc27-sbc-set-by-ea", params); }
    public Object fc27SbcSet(Map<String, ?> params) { return request("futgg-fc27-sbc-set", params); }
    public Object fc27SeasonPass(Map<String, ?> params) { return request("futgg-fc27-season-pass", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
