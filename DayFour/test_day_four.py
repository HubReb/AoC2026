"""
Advent of Code 2026 - Day 4: Tests"""

import pytest

from DayFour import day_four


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ],
)
def test_calculate_number_of_minimum_required_instructions(data: str, expected: int):
    assert day_four.calculate_number_of_minimum_required_instructions(data) == expected
