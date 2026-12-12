"""Test for solution day three"""

import pathlib
from unittest.mock import mock_open, patch

import pytest

from .day_three import collect_squares, read_input_from_file

DATA = """#...#
.....
.....
.....
#...#"""

DATA2 = """.#..#
.....
.....
.#..#
....."""

DATA3 = """#..#
.##.
.##.
#..#
"""

def get_lines_from_data(data: str):
    """Get test data"""
    return [d.strip() for d in data.split("\n") if d.strip()]


def test_read_input_from_file():
    mock_data = mock_open(read_data=DATA)
    file = pathlib.Path("DayThree/example_input.txt")
    with patch("builtins.open", mock_data):
        lines = read_input_from_file(file)
    assert lines[0] == "#...#"
    assert lines[1] == "....."
    assert lines[2] == "....."
    assert lines[3] == "....."
    assert lines[4] == "#...#"


@pytest.mark.parametrize("data, expected", [[DATA, [1, 0, 0, 0, 0]], [DATA2, [1,0,0,0,0]], [DATA3, [1, 1, 0, 0]]])
def test_collect_squares(data, expected):
    lines = get_lines_from_data(data)
    assert collect_squares(lines[0], 0, lines) == expected[0]
    assert collect_squares(lines[1], 1, lines) == expected[1]
    assert collect_squares(lines[2], 2, lines) == expected[2]
    assert collect_squares(lines[3], 3, lines) == expected[3]
    if len(lines) > 4:
        assert collect_squares(lines[4], 4, lines) == expected[4]


def test_find_squares():
    assert False