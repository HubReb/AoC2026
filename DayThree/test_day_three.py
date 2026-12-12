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


@pytest.fixture
def get_data():
    """Get test data"""
    return [d.strip() for d in DATA.split("\n") if d.strip()]


@pytest.fixture
def get_data_second():
    """Get test data"""
    return [d.strip() for d in DATA2.split("\n") if d.strip()]


@pytest.fixture
def get_data_for_third_example():
    """Get test data"""
    return [d.strip() for d in DATA3.split("\n") if d.strip()]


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


def test_collect_squares(get_data):
    assert collect_squares(get_data[0], 0, get_data) == 1
    assert collect_squares(get_data[1], 1, get_data) == 0
    assert collect_squares(get_data[2], 2, get_data) == 0
    assert collect_squares(get_data[3], 3, get_data) == 0
    assert collect_squares(get_data[4], 4, get_data) == 0


def test_collect_squares_second(get_data_second):
    assert collect_squares(get_data_second[0], 0, get_data_second) == 1
    assert collect_squares(get_data_second[1], 1, get_data_second) == 0
    assert collect_squares(get_data_second[2], 2, get_data_second) == 0
    assert collect_squares(get_data_second[3], 3, get_data_second) == 0
    assert collect_squares(get_data_second[4], 4, get_data_second) == 0


def test_collect_squares_third(get_data_for_third_example):
    assert (
        collect_squares(get_data_for_third_example[0], 0, get_data_for_third_example)
        == 1
    )
    assert (
        collect_squares(get_data_for_third_example[1], 1, get_data_for_third_example)
        == 1
    )
    assert (
        collect_squares(get_data_for_third_example[2], 2, get_data_for_third_example)
        == 0
    )
    assert (
        collect_squares(get_data_for_third_example[3], 3, get_data_for_third_example)
        == 0
    )


def test_find_squares():
    assert False