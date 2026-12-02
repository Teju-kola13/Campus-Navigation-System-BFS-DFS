from time import perf_counter

def measure_execution(function, *args, **kwargs):
    """Run a function and return its result and elapsed seconds."""
    start = perf_counter()
    result = function(*args, **kwargs)
    elapsed = perf_counter() - start
    return result, elapsed
