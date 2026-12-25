"""Solution for day 4"""

from pathlib import Path


def calculate_number_of_minimum_required_instructions(data: str) -> int:
    """
    Calculate number of minimum required instructions

    Args:
        data (): instruction string to be produced
    Returns:
        number of minimum required instructions
    """
    k = 1
    while not verify_number_of_instructions(data, k):
        k += 1
    return k


def verify_number_of_instructions(data: str, k: int) -> bool:
    """
        Verify the number of instruction passes the barcode creation
    Args:
        data ():  string to be passes
        k (): number of instructions

    Returns:
        true if passed, else False
    """
    instruction_at_index: dict[int, str] = {}
    for index, instruction in enumerate(data):
        if instruction == "?":
            continue
        step = index % k
        if step not in instruction_at_index:
            instruction_at_index[step] = instruction
            continue
        if instruction != instruction_at_index[step]:
            return False
    return True


def read_input_from_file(file: Path) -> list[str]:
    """Read text input from file"""
    return [text.strip() for text in file.read_text().split("\n") if text]


print(
    sum(
        [
            calculate_number_of_minimum_required_instructions(barcode)
            for barcode in read_input_from_file(Path("input.txt"))
        ]
    )
)
