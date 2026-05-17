# how to create a First/Second/Third dimention array
import numpy as np

# First Dimention

array_1d = np.array([12,2,3])

print(array_1d.shape);
print(array_1d.ndim);


# Second Dimention 

array_2d = np.array([ [12,32,23],
                      [67,89,67] ])
print(array_2d.shape)
print(array_2d.ndim)

# third Dimention 
# A cube: multiple 2D table stacked , shape : [blocks , rows , cols]

array_3d = np.array([ [[12,32],[34,45]],
                      [[12,32],[34,45]]  ])
print(array_3d.shape)
print(array_3d.ndim) # show dimentions
print(array_3d.size) # show dimentions
print(array_3d.dtype) # show dimentions

# Zero array
zero_array = np.zeros((2,3))
print(zero_array);

# onces array 
once_array = np.ones((2,3))
print(once_array)

# constant array 
const_array = np.full((3,3),23)
print(const_array)

# identity array 
identity_array = np.eye(3)
print(identity_array)

# arrange array 
arange_array = np.arange(0,10,2)
print(arange_array)

linespace_array = np.linspace(0,10,5)
print(linespace_array)

