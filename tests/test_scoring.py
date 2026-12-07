import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from scoring import average_score, pick_winner, quality_score, validate_inputs


def test_average_and_quality():
    scores = {"a": 5, "b": 5, "c": 4, "d": 5, "e": 4}
    assert average_score(scores) == 4.6
    assert quality_score(4.6) == 92.0


def test_equal_scores_tie():
    assert pick_winner(4.0, 4.0) == "Tie"


def test_winner():
    assert pick_winner(4.2, 3.8) == "Response A"
    assert pick_winner(2.0, 3.0) == "Response B"


def test_empty_input():
    assert len(validate_inputs("", "", "")) == 3
    assert validate_inputs("hi", "a", "b") == []
