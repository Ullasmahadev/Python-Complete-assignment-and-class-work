def factorial(n, level=0):
    # Print the current function call with indentation
    print("    " * level + f"factorial({n})")

    if n == 1:
        print("    " * level + "return 1")
        return 1

    result = n * factorial(n - 1, level + 1)

    print("    " * level + f"return {result}")
    return result


n = int(input("Enter a number: "))

print("\nRecursion Tree and Return:")
result = factorial(n)

print(f"\nFactorial = {result}")