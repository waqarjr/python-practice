# random number in Numpy 
import numpy as np 
"""
Generates random decimal numbers between 0 and 1.

"""
random = np.random.rand(6)
print(random)

# Generate 2D array
print(np.random.rand(2,3))

"""
Random Integers 
Syntax : np.random.randint(low, high, size)
size -> shape
"""
random_integer = np.random.randint(1,8,5)
print(random_integer)

#2D Integer Array
print(np.random.randint(1,10,(2,3)))

"""
# np.random.choice()
Selects random elements.
shuffle -> mix array
seed  -> fix randomness
randn -> normal distribution
"""
arr = [10,20,30,40]
print(np.random.choice(arr))

# unique and sorting
unique = np.random.randint(1,8,10)
print(unique)
print(np.unique(unique))

# sorting 
sorting = np.array([6 ,2, 5, 2, 1, 7, 5, 2, 5, 5])
print(np.sort(sorting))