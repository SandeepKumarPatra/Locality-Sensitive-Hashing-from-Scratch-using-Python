# Locality-Sensitive-Hashing-from-Scratch-using-Python


This project implements **Locality Sensitive Hashing (LSH)** from scratch using Python and NumPy.

LSH is an algorithm used for **Approximate Nearest Neighbor Search** in high dimensional spaces. It is commonly used in:

- Recommendation systems
- Image similarity search
- Vector databases
- Large scale machine learning systems

Instead of comparing every vector with every other vector, LSH hashes similar points into the same bucket using random hyperplanes.

---

## How it Works

1. Generate random hyperplanes.
2. Project data points onto the hyperplanes.
3. Create a binary hash signature based on the sign of the projection.
4. Store vectors in buckets based on the hash key.
5. Query vectors are hashed the same way to retrieve candidate neighbors.

