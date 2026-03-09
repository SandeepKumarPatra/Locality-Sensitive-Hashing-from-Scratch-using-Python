import numpy as np
from lsh import creating_LSH_dictionary, query_lsh


# Generate random dataset
points = np.random.randn(10, 5)

# Number of hyperplanes
no_of_hyperplanes = 3

# Build LSH dictionary
lsh_dict, hyperplanes = creating_LSH_dictionary(points, no_of_hyperplanes)

print("LSH Buckets:")
for key, value in lsh_dict.items():
    print(key, "->", len(value), "points")

# Query vector
xq = np.random.randn(5)

print("\nQuery Point:")
print(xq)

# Retrieve candidate neighbors
neighbors = query_lsh(xq, lsh_dict, hyperplanes)

print("\nCandidate Neighbors:")
for n in neighbors:
    print(n)
