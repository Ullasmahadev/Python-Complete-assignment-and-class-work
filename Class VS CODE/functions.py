#function with positional arguments
def greet(name, age):
    print(f"Hello, {name}! You are {age} years old.")

greet("Alice", 30)
greet("Bob", 25)

#function with postional only arguments
def add(a, b, /):
    return a + b

result = add(5, 3)
print(result)

#function with variable length arguments
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

result = sum_numbers(1, 2, 3, 4, 5)
print(result)

#funnction with keyword arguments
def introduce(name, age, city):
    print(f"My name is {name}, I am {age} years old, and I live in {city}.")    

introduce(name="Charlie", age=35, city="New York")

#function with keyword only arguments
def calculate_area(*, length, width):
    return length * width

area = calculate_area(length=5, width=3)
print(area)

#student details using variable lenght keyword arguments **kwargs
def student_details(**details):
    for key, value in details.items():
        print(key, ":",value)
student_details(name="Rahul",age=22,course="MCA",semester=2)

#students details using both *args and **kwargs
def student_info(*args, **kwargs):
    print("Student Names:")
    for name in args:
        print(name)
    
    print("\nStudent Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

student_info("Alice", "Bob", name="Charlie", age=22)

#binary search function using recursive function
def binary_search(arr, target, low, high):
    if low > high:
        return -1  # Target not found

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid  # Target found
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)  # Search in the right half
    else:
        return binary_search(arr, target, low, mid - 1)  # Search in the left half

# Example usage
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 7
result = binary_search(arr, target, 0, len(arr) - 1)
if result != -1:
    print(f"Element {target} found at index {result}.")
else:
    print(f"Element {target} not found in the array.")

#differnece between print() and return statement
def print_vs_return(x):
    print(f"Printing value: {x}")  # This will print the value to the console
    return x+1  # This will return the value to the caller

result = print_vs_return(5)
print(result)

#returning multiple values from a function
def calculate(a, b):
    sum_result = a + b
    diff_result = a - b
    return sum_result, diff_result  # Returning multiple values as a tuple

result_sum, result_diff = calculate(10, 5)
print(f"Sum: {result_sum}, Difference: {result_diff}")

#local variables and global variables
global_var = "I am a global variable"

def my_function():
    local_var = "I am a local variable"
    print(global_var)  # Accessing global variable
    print(local_var)   # Accessing local variable

my_function()

#using global keyword to modify global variable
counter = 0  # Global variable