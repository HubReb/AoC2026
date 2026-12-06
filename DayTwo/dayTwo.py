waypoint_pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def determine_travel_distance(pattern: str, program: str) -> int:
    """ Determine the distance the robot travels with the program"""
    if program == "" or program is None or not pattern or pattern == "":
        return 0
    program_pointer = 0
    pattern_pointer = 0
    distance = 0
    counter = 0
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
    """ Read text file and convert to puzzle input."""
    with open(filename, "r") as file:
        text = file.read()
    return text


assert(determine_travel_distance(waypoint_pattern, "obbvb") == 16)
assert(determine_travel_distance(waypoint_pattern, "vbgyor") == 30)
assert(determine_travel_distance(waypoint_pattern, "vvvvvv") == 35)
print(determine_travel_distance(waypoint_pattern, get_puzzle_input("input.txt")))