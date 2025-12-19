import time
from typing import Callable


def timing(func: Callable):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        cost = time.time() - start
        print(f"[TIMING] {func.__name__} cost: {cost:.4f}s")
        return result
    return wrapper
