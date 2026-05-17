from typing import Final
array = tuple((1, 3))
print(array)


# file = open("/context.txt", "r")
# print(file.read())

value = input("Enter something: ")

try:
    num = float(value)
    print("It is a number")
except ValueError:
    print("It is a string")

# type annotation
first_Number: str = "Waqar"
Second_Number: str = "Ahmad"
print(first_Number, Second_Number)

a, b = 10, "20"

try:
    print(a + b)
except TypeError as error:
    print(f"Something went wrong {error}")


name: Final[str] = 'waqar'
print(name)
name: str = "Ahmad"
print(name)
