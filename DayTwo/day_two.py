from pathlib import Path
from typing import Any

waypoint_pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def determine_travel_distance(pattern: str, program: str) -> int:
    """Determine the distance the robot travels with the program"""
    if program == "" or program is None or not pattern or pattern == "":
        return 0
    program_pointer = 0
    pattern_pointer = 1
    distance = 0
    counter = 1
    while program_pointer < len(program):
        if pattern_pointer == len(pattern):
            pattern_pointer = 0
        if program[program_pointer] != pattern[pattern_pointer]:
            pattern_pointer += 1
            counter += 1
            continue
        distance += counter
        program_pointer += 1
        pattern_pointer += 1
        counter = 1
    return distance


def get_puzzle_input(filename: str) -> str:
    """Read text file and convert to puzzle input."""
    filepath = Path(filename)
    with Path.open(filepath, mode="r") as file:
        return file.read().strip()


def determine_maximum_travel_distance(pattern: str, program: str) -> int:
    """Determine the maximum travel distance"""
    if program == "" or not pattern or pattern == "":
        return 0
    program_pool = {}
    distance = 0
    current_color = pattern[0]
    distances = create_distances(current_color, pattern, program)
    create_letter_pool(program, program_pool)
    while sum(program_pool.values()) > 0:
        if program_pool.get(current_color, 0) > 0:
            distance += 6
            program_pool[current_color] -= 1
            continue
        possible_distances = [
            (c, next_distance)
            for left, c, next_distance in distances
            if left == current_color
        ]
        prev_color = current_color
        next_element = max(possible_distances, key=lambda x: x[1])
        current_color = next_element[0]
        next_distance = next_element[1]
        distances = [
            (left, c, next_distance)
            for left, c, next_distance in distances
            if c != current_color and left != prev_color
        ]
        distance += next_distance
        program_pool[current_color] -= 1
    return distance


def create_letter_pool(program: str, program_pool: dict[Any, Any]):
    """Create the letter pool"""
    for letter in program:
        if not program_pool.get(letter):
            program_pool[letter] = 1
            continue
        program_pool[letter] += 1


def create_distances(current_color: str, pattern: str, program: str) -> list[Any]:
    """Create the distances array"""
    distances = []
    for left in pattern:
        for right in pattern:
            if is_invalid_combination(current_color, left, program, right):
                continue
            if pattern.index(right) - pattern.index(left) < 0:
                part = len(pattern) - pattern.index(left) + pattern.index(right)
            else:
                part = pattern.index(right) - pattern.index(left)
            distances.append((left, right, part))
    return distances


def is_invalid_combination(current_color: str, left: str, program: str, r: str) -> bool:
    """Check if the combination is valid"""
    return (
        r in (left, current_color)
        or (left not in program and left != current_color)
        or r not in program
    )


assert(determine_travel_distance(waypoint_pattern, "obbvb") == 16)
assert(determine_travel_distance(waypoint_pattern, "vbgyor") == 30)
assert(determine_travel_distance(waypoint_pattern, "vvvvvv") == 35)
print(determine_travel_distance(waypoint_pattern, get_puzzle_input("input.txt")))
print(determine_maximum_travel_distance("roygbv", "vrvbvg"))
print(determine_maximum_travel_distance("roygbv", "groovyyoyo"))
assert(determine_maximum_travel_distance("roygbv", "vrvbvg") == 33)
assert(determine_maximum_travel_distance("roygbv", "groovyyoyo") == 55)
assert(determine_maximum_travel_distance("roygbv", "roygbvroygbvroygbv") == 103)
print(determine_maximum_travel_distance("roygbv", get_puzzle_input("input.txt")))