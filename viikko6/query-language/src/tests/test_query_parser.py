import unittest

from player import Player
from query_parser import parse
from statistics import Statistics
from t5 import QueryBuilder


class _LocalReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserTest(unittest.TestCase):
    def setUp(self):
        self.lafreniere = Player("Alexis Lafrenière", "NYR", 17, 28)
        self.brodzinski = Player("Jonny Brodzinski", "NYR", 12, 7)
        self.fox = Player("Adam Fox", "NYR", 10, 51)
        self.phi_match = Player("PHI match", "PHI", 9, 10)
        self.phi_too_many_goals = Player("PHI at goal limit", "PHI", 10, 12)
        self.edm_match = Player("EDM match", "EDM", 40, 10)
        self.edm_below_limit = Player("EDM below point limit", "EDM", 9, 40)
        self.stats = Statistics(_LocalReader([
            self.lafreniere,
            self.brodzinski,
            self.fox,
            Player("NYR at upper limit", "NYR", 20, 10),
            Player("NYR below lower limit", "NYR", 9, 10),
            self.phi_match,
            self.phi_too_many_goals,
            self.edm_match,
            self.edm_below_limit,
        ]))

    def test_team_identifiers_are_normalized(self):
        player = Player("Ranger", "NYR", 0, 0)
        for team in ("NYR", "nyr", "NyR"):
            with self.subTest(team=team):
                self.assertTrue(parse(f"team={team}").test(player))
        self.assertFalse(parse("team = phi").test(player))

    def test_signed_integer_boundaries(self):
        for query, attribute, value, expected in (
            ("goals>=-10", "goals", -11, False),
            ("goals>=-10", "goals", -10, True),
            ("assists < -2", "assists", -3, True),
            ("assists < -2", "assists", -2, False),
            ("goals >= 0", "goals", 0, True),
            ("goals < 20", "goals", 19, True),
            ("goals < 20", "goals", 20, False),
        ):
            with self.subTest(query=query, value=value):
                player = Player("Fixture", "NYR", 0, 0)
                setattr(player, attribute, value)
                self.assertEqual(parse(query).test(player), expected)

    def test_points_uses_the_player_total(self):
        matcher = parse("points >= 50")
        self.assertTrue(matcher.test(self.edm_match))
        self.assertFalse(matcher.test(self.edm_below_limit))

    def test_nyr_example_with_normalized_team_and_whitespace(self):
        for query in (
            "team = NYR and goals >= 10 and goals < 20",
            " \tteam=nyr and\n goals>=10 and goals<20  ",
        ):
            with self.subTest(query=query):
                self.assertEqual(
                    self.stats.matches(parse(query)),
                    [self.lafreniere, self.brodzinski, self.fox],
                )

    def test_and_with_negative_thresholds(self):
        matcher = parse("team = nyr and goals >= -10 and assists < -2")
        self.assertTrue(matcher.test(Player("Match", "NYR", -10, -3)))
        self.assertFalse(matcher.test(Player("Wrong team", "PHI", -10, -3)))
        self.assertFalse(matcher.test(Player("Too few goals", "NYR", -11, -3)))
        self.assertFalse(matcher.test(Player("Too many assists", "NYR", -10, -2)))

    def test_or_accepts_each_alternative(self):
        for query, teams in (
            ("team = nyr or team = phi", ("NYR", "PHI")),
            ("team = nyr or team = phi or team = edm", ("NYR", "PHI", "EDM")),
        ):
            with self.subTest(query=query):
                matcher = parse(query)
                for team in ("NYR", "PHI", "EDM", "BOS"):
                    self.assertEqual(matcher.test(Player("Fixture", team, 0, 0)), team in teams)

    def test_and_binds_more_strongly_on_either_side_of_or(self):
        for query in (
            "team = phi or team = edm and points >= 50",
            "team = edm and points >= 50 or team = phi",
        ):
            with self.subTest(query=query):
                self.assertEqual(
                    self.stats.matches(parse(query)),
                    [self.phi_match, self.phi_too_many_goals, self.edm_match],
                )

    def test_exercise_six_query_matches_builder_query(self):
        query = "team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50"
        equivalent = QueryBuilder().one_of(
            QueryBuilder().plays_in("PHI").has_at_least(10, "assists").has_fewer_than(10, "goals"),
            QueryBuilder().plays_in("EDM").has_at_least(50, "points"),
        ).build()

        matches = self.stats.matches(parse(query))
        self.assertEqual(matches, [self.phi_match, self.edm_match])
        self.assertEqual(matches, self.stats.matches(equivalent))

    def test_invalid_queries_raise_value_error(self):
        for query in (
            "",
            "  ",
            "team =",
            "team >= NYR",
            "team = 10",
            "team = and",
            "name >= 10",
            "goals = 10",
            "goals > 10",
            "goals <= 10",
            "goals >=",
            "goals >= ten",
            "goals >= -",
            "goals >= - 10",
            "goals >= 1.5",
            "goals >= 10!",
            "goals >= 10 extra",
            "goals >= 10 team = NYR",
            "team = NYR and",
            "team = NYR or",
            "team = NYR and and goals >= 10",
            "team = NYR or or goals >= 10",
            "team = NYR or and goals >= 10",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)
