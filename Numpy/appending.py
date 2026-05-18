# Append in Numpy array 
"""
numpy.append(array, values, axis=None)
Parameters
array → original array
values → values to add
axis → direction of append
None → array becomes flattened (default)
0 → append rows
1 → append columns

"""
import numpy as np

mul_arr = np.array([1, 2, 3])

new_mul_arr = np.append(mul_arr, [4, 5, 6])

print(new_mul_arr)
"""
appending row in 2D array *new_arr = np.append(arr, [[5, 6]], axis=0)*
appending colums in 2D array *new_arr = np.append(arr, [[5], [6]], axis=1)*
**np.append() does not change the original array. It creates and returns a new array.**

"""

# contatenation in numpy array 
"""
Concatenate() is used to join two or more arrays together.
Syntax : numpy.concatenate((array1, array2), axis=0)

array1, array2 → arrays to join
axis
0 → join by rows (vertical)
1 → join by columns (horizontal)
"""
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = np.concatenate((a, b))

print(c)
"""
| Feature          |  append()      |  concatenate()            |
| ---------------- | -------------- | ------------------------- |
| Purpose          | Add elements   | Join arrays               |
| Default Behavior | Flattens array | Keeps dimensions          |
| Speed            | Slower         | Better for joining arrays |
| Multiple Arrays  | Less suitable  | Best choice               |

"""
# inserting 
"""
insert() is used to add values at a specific position in an array.
Syntax : numpy.insert(array, index, values, axis=None)

"""
inserting_arr = np.array([1, 2, 3])
inserting_new_arr = np.insert(inserting_arr, 1, [8, 9])
print(inserting_new_arr)

# Delete indexing 
"""
delete() is used to remove elements from an array.
Syntax : numpy.delete(array, index, axis=None)
"""

delete_arr = np.array([10, 20, 30, 40, 50])

delete_new_arr = np.delete(delete_arr, [1, 3])

print(delete_new_arr)

# spliting Array 
"""
Splits array into equal parts.
Syntax : *np.split(array, sections)*

"""
array = np.array([1,2,3,4,5,6])
print(np.split(array, 3))

#np.hsplit() → Horizontal Split
hsplit_arr = np.array([[1,2,3,4],
                [5,6,7,8]])
print(np.hsplit(hsplit_arr, 2))

# np.vsplit() → Vertical Split
vsplit_arr = np.array([[1,2],
                [3,4],
                [5,6],
                [7,8]])

print(np.vsplit(vsplit_arr, 2))

# Stacking Arrays
"""
Stacking means combining arrays together.
np.vstack() → Vertical Stack (means adding array in row-wise)
*Columns must be same.*
"""
vstack_a = np.array([1,2,3])
vstack_b = np.array([4,5,6])

print(np.vstack((vstack_a,vstack_b)))

"""
np.hstack() → Horizontal Stack (Adds arrays column-wise.)
*Rows must match.*
"""
hstack_a = np.array([1,2,3])
hstack_b = np.array([4,5,6])

print(np.hstack((hstack_a,hstack_b)))
"""
np.stack() → New Axis Stack
*Creates a completely new dimension.*
Syntax : np.stack((a,b), axis=0)

**vstack ->Combines vertically in existing dimension.
Stack -> Creates a new axis/dimension.**
"""
"""
| Function      | Work                |
| ------------- | ------------------- |
| `np.split()`  | Split array equally |
| `np.hsplit()` | Split columns       |
| `np.vsplit()` | Split rows          |
| `np.vstack()` | Join vertically     |
| `np.hstack()` | Join horizontally   |
| `np.stack()`  | Join with new axis  |

"""