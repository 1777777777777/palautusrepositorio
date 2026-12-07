import re

from t5 import QueryBuilder


_IDENTIFIER = r"[A-Za-z]+"
_INTEGER = r"-?[0-9]+"
_TOKEN = re.compile(rf"\s+|>=|[=<]|{_IDENTIFIER}|{_INTEGER}")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def _tokenize(query):
    tokens = []
    position = 0
    while position < len(query):
        match = _TOKEN.match(query, position)
        if match is None:
            raise ValueError(f"Unexpected character {query[position]!r} at position {position + 1}")
        token = match.group()
        if not token.isspace():
            tokens.append(token)
        position = match.end()
    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = iter(tokens)
        self._current = next(self._tokens, None)

    def _take(self, expected):
        token = self._current
        if token is None:
            raise ValueError(f"Expected {expected}, got end of query")
        self._current = next(self._tokens, None)
        return token

    def _accept(self, token):
        if self._current != token:
            return False
        self._take(repr(token))
        return True

    def _condition(self, builder):
        attribute = self._take("an attribute")
        if attribute == "team":
            if not self._accept("="):
                raise ValueError("Expected '=' after 'team'")
            team = self._take("a team identifier")
            if not re.fullmatch(_IDENTIFIER, team) or team in {"and", "or"}:
                raise ValueError(f"Expected a team identifier, got {team!r}")
            return builder.plays_in(team.upper())

        if attribute not in _NUMERIC_ATTRIBUTES:
            raise ValueError(f"Expected 'team', 'goals', 'assists', or 'points', got {attribute!r}")
        operator = self._take("'>=' or '<'")
        if operator not in {">=", "<"}:
            raise ValueError(f"Expected '>=' or '<', got {operator!r}")
        number = self._take("an integer")
        if not re.fullmatch(_INTEGER, number):
            raise ValueError(f"Expected an integer, got {number!r}")
        if operator == ">=":
            return builder.has_at_least(int(number), attribute)
        return builder.has_fewer_than(int(number), attribute)

    def _conjunction(self):
        builder = self._condition(QueryBuilder())
        while self._accept("and"):
            builder = self._condition(builder)
        return builder

    def parse(self):
        conjunctions = [self._conjunction()]
        while self._accept("or"):
            conjunctions.append(self._conjunction())
        if self._current is not None:
            raise ValueError(f"Expected 'and', 'or', or end of query, got {self._current!r}")
        if len(conjunctions) == 1:
            return conjunctions[0].build()
        return QueryBuilder().one_of(*conjunctions).build()


def parse(query: str):
    """Build a player matcher from a query string, or raise ValueError."""
    return _Parser(_tokenize(query)).parse()
