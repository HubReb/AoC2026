"""Solution for day one"""

from pathlib import Path


def get_three_most_often_or_least_often_seen_ids(
    id_list: list[int], least: bool = False
) -> list[int]:
    """
    Get a list of the three ids most often present in the list.

    :param id_list: list of integers
    :type id_list: int
    """
    id_appearances: dict[int, int] = {}
    for item in id_list:
        if id_appearances.get(item) is None:
            id_appearances[item] = 1
            continue
        id_appearances[item] += 1
    return [
        id_used
        for id_used, _ in sorted(
            id_appearances.items(),
            key=lambda x: x[1],
            reverse=not least,
        )
    ][:3]


def get_product_of_list(id_list: list[int]) -> int:
    """Get product of numbers in list"""
    product = 1
    for item in id_list:
        product *= item
    return product


assert get_three_most_often_or_least_often_seen_ids(
    [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
) == [57, 43, 76]
assert get_three_most_often_or_least_often_seen_ids(
    [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ],
    least=True,
) == [55, 45, 78]
assert(get_product_of_list([57, 43, 76]) == 186276)
assert(get_product_of_list([55, 45, 78]) == 193050)


def get_puzzle_input(filename: str) -> list[int]:
    """Read text file and convert to puzzle input."""
    filepath: Path = Path(filename)
    with Path.open(filepath, mode="r") as file:
        text = file.read()
    return [int(line) for line in text.split("\n") if line]


print(
    get_product_of_list(
        get_three_most_often_or_least_often_seen_ids(get_puzzle_input("input.txt"))
    )
)
print(
    get_product_of_list(
        get_three_most_often_or_least_often_seen_ids(
            get_puzzle_input("input.txt"), least=True
        )
    )
)