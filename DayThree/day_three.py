""" Solution for day three """

from pathlib import Path


def read_input_from_file(file: Path) -> list[str]:
    """ Read text input from file"""
    if not file.is_file(): raise FileNotFoundError(f'File not found: {file}')
    with file.open():
        return [text.strip() for text in file.read_text().split('\n') if text]