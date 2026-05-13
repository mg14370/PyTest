import pytest
from count_word_matches import count_word_matches

# TEST EDGE CASES

# Fixture stellt die Randfall-Daten bereit
@pytest.fixture
def edge_case_inputs():
    return [
        ("", "word", 0),
        ("hello world", "", 0),
        ("", "", 0),
        ("hello  world", "world", 1),
        (" cat ", "cat", 1),
        ("cat,dog cat", "cat", 1),
        ("x y z", "x", 1),
    ]


def test_edge_cases(edge_case_inputs):
    for text, target, expected in edge_case_inputs:
        assert count_word_matches(text, target) == expected


"""
pytest test_edge_cases.py
"""
