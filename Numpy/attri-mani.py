import numpy as np 
# initalized numpy 

# Array Manipulation
# These techniques allow you to change the structure of your data without necessarily changing the values

array = np.array([ [  [1,2,3,4],[5,6,7,8],[9,10,11,12] ],
                                [  [1,2,3,4],[5,6,7,8],[9,10,11,12] ], ])

# print(array.ndim)

# arrat data type 
# print(array.dtype)

# Shape 
# print(array.shape)

# change dataType 
# print(array.astype(float))

"""
indexing : array[0] -> means the entire first matrix 
           array[0,0] -> means first row of the first matrix 
           array[0,0,0] -> means first element of the first row of the entire matrix  
"""
# updating the number 

# array[0][0][0] = 12;
# print(array)

# arrange array 
"""
in arrange we can create array with out using arr.nparray([])
this take 3 parameters first one is start value , second one is a end value and the third one is a number of iteration 
"""
arrange_array = np.arange(6) 
print(arrange_array)
# reshape array 
"""
by and this the help of we can change the format of any from 1d->2d array like that
"""
reshape_array =  arrange_array.reshape((2,3))
print(reshape_array)

# Flattering array 
"""
this is used to convert 2d->1d , in simple words to convert array into flat
"""
flattering_array = np.array([[1,2,4,4,5],[2,3,6,7,7]])
print(flattering_array.flatten())

# transposed array
"""
means convert row into col and col into the row 
"""
print(reshape_array.T)

# Advance indexing 