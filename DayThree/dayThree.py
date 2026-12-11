""" Solution for day three """

from pathlib import Path


def read_input_from_file(filename: Path) -> list[str]:
    """ Read text input from file"""
    if not filename.is_file(): raise FileNotFoundError(f'File not found: {filename}')
    with open(filename) as f:
        return [text.strip() for text in f.read().split('\n') if text]