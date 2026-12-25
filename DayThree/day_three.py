"""Solution for day three"""

from pathlib import Path


def read_input_from_file(file: Path) -> list[str]:
    """Read text input from file"""
    return [text.strip() for text in file.read_text().split("\n") if text]


def count_squares_in_grid(square_array: list[str]) -> int:
    """Count all squares"""
    if not square_array:
        return 0
    square_counter = 0
    for row_counter, row in enumerate(square_array):
        square_counter += collect_squares(row, row_counter, square_array)
    return square_counter


def collect_squares(row: str, row_counter: int, square_array: list[str]) -> int:
    """
    Collect the number of squares starting by the row.
    :param row: row of the grid
    :type row: str
    :param row_counter: index within the row
    :type row_counter: int
    :param square_array: grid of the square
    :type square_array: list[str]
    :return: number of collected squares
    :rtype: int
    """
    square_counter = 0
    for step in range(len(row)):
        if row[step] != "#":
            continue
        for traversal_step in range(1, len(row) - step):
            if row_counter + traversal_step >= len(row):
                break
            if row[step + traversal_step] != "#":
                continue
            if square_array[row_counter + traversal_step][step] != "#":
                continue
            if square_array[row_counter + traversal_step][step + traversal_step] != "#":
                continue
            square_counter += 1
    return square_counter


def collect_rotated_squares(row: str, row_counter: int, square_array: list[str]) -> int:
    """
    Collect the number of squares starting by the row.
    :param row: row of the grid
    :type row: str
    :param row_counter: index within the row
    :type row_counter: int
    :param square_array: grid of the square
    :type square_array: list[str]
    :return: number of collected squares
    :rtype: int
    """
    square_counter = 0
    for step in range(len(row)):
        if row[step] != "#":
            continue
        for row_step in range(len(square_array) - row_counter):
            if step - row_step < 0:
                continue
            for traversal_step in range(1, len(row) - step):
                if row_counter + row_step + traversal_step >= len(square_array):
                    continue
                if square_array[row_counter + row_step][step + traversal_step] != "#":
                    continue
                if (
                    square_array[row_counter + row_step + traversal_step][
                        step + traversal_step - row_step
                    ]
                    != "#"
                ):
                    continue
                if square_array[row_counter + traversal_step][step - row_step] != "#":
                    continue
                square_counter += 1
    return square_counter


# file = Path("input.txt")
# print(count_squares_in_grid(read_input_from_file(file)))
def count_rotated_squares_in_grid(square_array: list[str]) -> int:
    """Count all squares"""
    if not square_array:
        return 0
    square_counter = 0
    for row_counter, row in enumerate(square_array):
        square_counter += collect_rotated_squares(row, row_counter, square_array)
    return square_counter


# print(count_rotated_squares_in_grid(read_input_from_file(file)))
