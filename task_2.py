import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    """Yield all real numbers from the given text that are separated by spaces."""
    pattern = re.compile(r"(?<=\s)\d+\.\d+(?=\s)")
    for match in pattern.finditer(text):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """Sum all real numbers produced by the provided generator function."""
    return sum(func(text))
