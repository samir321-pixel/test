# Cache dictionary to store cached data
cache = {}
# Cache dictionary to store cached data
cache = {}


def compute_square(n):
    # Check if the result is already in the cache
    if n in cache:
        return cache[n]
    # Perform the computation
    result = n * n
    # Store the result in the cache
    cache[n] = result
    return result


compute_square(2)
compute_square(2)
compute_square(3)
compute_square(3)
compute_square(4)


def print_cache():
    for key, value in cache.items():
        print(f"Key: {key}, Value: {value}")


print_cache()  # Prints the contents of the cache
"""
Caching in Python refers to the technique of storing frequently accessed or computationally expensive data in a cache, which is a 
temporary storage location. The purpose of caching is to improve performance by reducing the need to regenerate or retrieve the data 
from its original source repeatedly.
"""
