"""
In NumPy, broadcasting means:
NumPy automatically makes arrays compatible for mathematical operations even when their shapes are different.
It helps perform operations without manually repeating data.

"""
import numpy as np

arr = np.array([1,2,3])

print(arr + 10)
# 2D + Scalar
arr = np.array([[1,2],
                [3,4]])

print(arr * 2)

# Row Broadcasting
a = np.array([[1,2,3],
              [4,5,6]])
b = np.array([10,20,30])
print(a + b)

# Column Broadcasting
Column_BC_a = np.array([[1,2,3],
              [4,5,6]])

Column_BC_b = np.array([[10],
              [20]])

print(Column_BC_a + Column_BC_b)

"""
Broadcasting Rules
Two dimensions are compatible when:

They are equal & One of them is 1
Advantages = Faster -> Less memory -> Cleaner code -> No manual loops
"""

# vectorization 
"""
In NumPy, vectorization means: Performing operations on entire arrays at once instead of using loops.
It makes code: faster -> shorter -> cleaner
""" 
"""
Why Vectorization is Fast

NumPy operations are written in: C optimized low-level code

So array operations are much faster than Python loops.
*Vectorization and BroadCasting work together 
Vectorization → add all elements together
Broadcasting → repeat 10* One operation on whole array.
"""

# handle missing value 
# Numpy give us a facility to handle missing data
""" Creating missing data """ 

missing_data = np.array([1, 2, np.nan, 4])

print(missing_data)

# Detect missing value

print(np.isnan(missing_data))


# count missing data 
print(np.isnan(missing_data).sum())

# Replace Nan with mean 
mean = np.nanmean(missing_data)
"""
np.where(condition, value_if_true, value_if_false)
"""
clean = np.where(np.isnan(missing_data),mean,missing_data)
print(clean)
