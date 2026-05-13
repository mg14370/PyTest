import pytest
from count_word_matches import count_word_matches

# TEST INVALID INPUTS

@pytest.fixture
def invalid_inputs():
    return [
        (None, "word", 0),
        ("hello world", None, 0),
        (123, "word", AttributeError),
        ("hello world", 456, AttributeError),
        (["hello", "world"], "world", AttributeError),
        ("hello world", ["world"], AttributeError),
    ]

def test_count_invalid_inputs(invalid_inputs):
    for text, target, expected in invalid_inputs:
        if expected is AttributeError:
            with pytest.raises(AttributeError):
                count_word_matches(text, target)
        else:
            assert count_word_matches(text, target) == expected


"""
pytest test_invalid_inputs.py
"""
