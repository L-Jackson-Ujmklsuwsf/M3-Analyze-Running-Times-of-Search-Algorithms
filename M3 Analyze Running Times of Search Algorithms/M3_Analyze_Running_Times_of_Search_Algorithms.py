import random
from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search

# Random list
arr = [random.randint(1, 100) for _ in range(20)]

# Chance of 50%
target = random.choice(arr) if random.random() < 0.5 else 999

# Binary search sort
arr = sorted(arr)

print("Array:", arr)
print("Target:", target)

# Recursive Binary Search
index = recursive_binary_search(arr, target, 0, len(arr) - 1)
print("Recursive Binary Search:", index if index != -1 else "Not found")

# Iterative Binary Search
index = iterative_binary_search(arr, target)
print("Iterative Binary Search:", index if index != -1 else "Not found")

# Sequential Search
index = sequential_search(arr, target)
print("Sequential Search:", index if index != -1 else "Not found")