"""Solution for day 4"""
import itertools
from pathlib import Path


def calculate_number_of_minimum_required_instructions(data: str) -> int:
    """
    Calculate number of minimum required instructions

    Args:
        data (): instruction string to be produced
    Returns:
        number of minimum required instructions
    """
    return next(k for k in itertools.count(1) if verify_number_of_instructions(data, k))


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
        if instruction_at_index.setdefault(index % k, instruction) != instruction:
            return False
    return True


def read_input_from_file(file: Path) -> str:
    """Read text input from file"""
    return "".join(file.read_text().split())


if __name__ == "__main__":
    barcode = read_input_from_file(Path(__file__).with_name("input.txt"))
    print(calculate_number_of_minimum_required_instructions(barcode))