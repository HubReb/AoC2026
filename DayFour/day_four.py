"""Solution for day 4"""


def calculate_number_of_minimum_required_instructions(data: str) -> int:
    """
    Calculate number of minimum required instructions

    Args:
        data (): instruction string to be produced
    """
    instructions = set(data)
    longest_sequence = ""
    for instruction in instructions:
        if instruction in longest_sequence:
            break
        longest_sequence += instruction
    if "?" not in longest_sequence:
        return len(longest_sequence)

    return 0