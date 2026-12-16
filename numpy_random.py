
import numpy as np

# 1. Generate one random integer between 1 and 100
print("Random Integer:")
print(np.random.randint(1, 101))

# 2. Generate five random integers
print("\nFive Random Integers:")
print(np.random.randint(1, 101, size=5))

# 3. Generate five random decimal numbers between 0 and 1
print("\nRandom Decimal Numbers:")
print(np.random.rand(5))

# 4. Generate a 2D random array
print("\n2D Random Array:")
print(np.random.randint(1, 101, size=(2, 3)))

# 5. Generate random numbers with a fixed seed
np.random.seed(42)

print("\nRandom Numbers With Seed:")
print(np.random.randint(1, 101, size=5))

# 6. Generate the same sequence again
np.random.seed(42)

print("\nRepeatable Random Numbers:")
print(np.random.randint(1, 101, size=5))

