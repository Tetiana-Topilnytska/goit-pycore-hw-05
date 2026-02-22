from typing import Callable, Dict


def caching_fibonacci() -> Callable[[int], int]:
    """Create a Fibonacci function with internal caching using a closure."""
    cache: Dict[int, int] = {}

    def fibonacci(n: int) -> int:
        """Calculate the n-th Fibonacci number.

        Uses recursion and cached values to avoid repeated computations.
        """
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci
