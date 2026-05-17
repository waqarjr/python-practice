# importing numpy 
import numpy as np

# what the differ bw list and Numpy

# using py creating a list and find avg number 

population = [12, 23,34,25,56,92]

total = 0
for number in population:
    total = total + number 

average = total / len(population)
print(int(average))

# using Numpy creating a list and find avg.

population_Numpy = np.array([12, 23,34,25,56,92])
average_Numpy = np.mean(population_Numpy)
print(int(average_Numpy))

# where to use list and numpy(array)
# list : small data , can handle mixed type data , heavy math operation can't be calculate by this
# numpy(array) : large data , fast cal , dont support mixed data type , can handle huge data like Ai/Ml


# list and numpy(array) different
array_list = [23, 34, "Waqar", 34.4]
print(array_list)
array_list_type = type(array_list)
print(array_list_type);

numpy_array = np.array([23, 34, 56, 34 , 22,"waqar",23.23]
                    #    ,dtype = int
                       )
#if we want to convert all type into same array we can simply pass type as a second parameter of array 
# for string  this will work like the same behaviour , but for float and int this show differ behave 
print(numpy_array)
numpy_array_type =  type(numpy_array)
print(numpy_array_type)