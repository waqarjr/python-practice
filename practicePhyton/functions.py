def sum(a, b):
    return a + b


num_1 = int(input("Enter first number : "))
num_2 = int(input("Enter second number : "))

addition = sum(num_1, num_2)
print("Sum of two numbers are ", addition)


def greet(name):
    return (f"hi {name}")


message = greet("Waqar")
file = open("context.txt", "w")
file.write(message)


# list
# What is a List
# Ordered collection
# Mutable(can change)
# Allows duplicate values
# Written using[]

fruits = ["apple", "banana", "mango",]
print(fruits)

# practice
fruits.append("orange")     # add
fruits.remove("banana")     # remove
fruits[0] = "grape"         # update

print(fruits)

# tuple
# Ordered collection
# Immutable (cannot change)
# Allows duplicates

colors = ("red", "green", "blue")
print(colors)


# set->  , unordered , mutable , no dublicate\
# Real-world use cases
# Unique user IDs
# Tags
# Permissions
# Email lists

numbers = {1, 2, 3, 3, 4}
print(numbers)
numbers.add(5)
numbers.remove(2)
print(numbers)

# <<<---- Important ---->>>>
# Editable data → List
# Read-only data → Tuple
# Unique data → Set

# Practical exemples (Real Life)
students = ["Ali", "Waqar", "Ali"]   # duplicates allowed → List
unique_students = set(students)     # remove duplicates → Set

print(unique_students)

if "Waqar" in students:
    print("Found")

# <<<--- input filelds --->>>
a, b = input("Enter two numbers: ").split()
print(list(a, b).append(1))

numbers = list(map(int, input("Enter numbers: ").split()))
print(numbers)
