while True:

    print("\n========== PATTERN MENU ==========")
    print("1. Increasing Right Triangle")
    print("2. Decreasing Right Triangle")
    print("3. Right-Aligned Increasing Triangle")
    print("4. Right-Aligned Decreasing Triangle")
    print("5. Full Pyramid")
    print("6. Inverted Pyramid")
    print("7. Diamond")
    print("8. Hollow Pyramid")
    print("9. Solid Square")
    print("10. Hollow Square")
    print("11. Number Square")
    print("12. Same Number Square")
    print("13. Increasing Number Triangle")
    print("14. Decreasing Number Triangle")
    print("15. Repeated Number Triangle")
    print("16. Reverse Number Triangle")
    print("17. Continuous Number Triangle")
    print("18. Number Pyramid")
    print("19. Increasing Alphabet Triangle")
    print("20. Repeated Alphabet Triangle")
    print("21. Continuous Alphabet Triangle")
    print("22. Reverse Alphabet Triangle")
    print("23. X Pattern")
    print("24. Plus Pattern")
    print("25. Hollow Diamond")
    print("26. Hourglass Pattern")
    print("27. Filter Numbers")
    print("28. Reverse String")
    print("0. Exit")

    choice = int(input("\nEnter pattern number: "))

    n = 5

    if choice == 0:
        print("Program ended.")
        break

    elif choice == 1:
        for i in range(1, n + 1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == 2:
        for i in range(n, 0, -1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == 3:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")
            for j in range(i):
                print("*", end=" ")
            print()

    elif choice == 4:
        for i in range(n, 0, -1):
            print(" " * (n - i), end="")
            for j in range(i):
                print("*", end=" ")
            print()

    elif choice == 5:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")
            print("* " * i)

    elif choice == 6:
        for i in range(n, 0, -1):
            print(" " * (n - i), end="")
            print("* " * i)

    elif choice == 7:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")
            print("* " * i)

        for i in range(n - 1, 0, -1):
            print(" " * (n - i), end="")
            print("* " * i)

    elif choice == 8:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")

            if i == 1:
                print("*")
            elif i == n:
                print("*" * (2 * n - 1))
            else:
                print("*" + " " * (2 * i - 3) + "*")

    elif choice == 9:
        for i in range(n):
            for j in range(n):
                print("*", end=" ")
            print()

    elif choice == 10:
        for i in range(n):
            for j in range(n):
                if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()

    elif choice == 11:
        for i in range(n):
            for j in range(1, n + 1):
                print(j, end=" ")
            print()

    elif choice == 12:
        for i in range(1, n + 1):
            for j in range(n):
                print(i, end=" ")
            print()

    elif choice == 13:
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 14:
        for i in range(n, 0, -1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 15:
        for i in range(1, n + 1):
            for j in range(i):
                print(i, end=" ")
            print()

    elif choice == 16:
        for i in range(1, n + 1):
            for j in range(n, n - i, -1):
                print(j, end=" ")
            print()

    elif choice == 17:
        num = 1

        for i in range(1, n + 1):
            for j in range(i):
                print(num, end=" ")
                num += 1
            print()

    elif choice == 18:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")

            for j in range(1, i + 1):
                print(j, end=" ")

            for j in range(i - 1, 0, -1):
                print(j, end=" ")

            print()

    elif choice == 19:
        for i in range(1, n + 1):
            for j in range(i):
                print(chr(65 + j), end=" ")
            print()

    elif choice == 20:
        for i in range(n):
            ch = chr(65 + i)

            for j in range(i + 1):
                print(ch, end=" ")

            print()

    elif choice == 21:
        ch = 65

        for i in range(1, n + 1):
            for j in range(i):
                print(chr(ch), end=" ")
                ch += 1
            print()

    elif choice == 22:
        for i in range(n, 0, -1):
            for j in range(i):
                print(chr(65 + j), end=" ")
            print()

    elif choice == 23:
        for i in range(n):
            for j in range(n):
                if j == i or j == n - i - 1:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()

    elif choice == 24:
        middle = n // 2

        for i in range(n):
            for j in range(n):
                if i == middle or j == middle:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()

    elif choice == 25:
        for i in range(1, n + 1):
            print(" " * (n - i), end="")

            if i == 1:
                print("*")
            else:
                print("*" + " " * (2 * i - 3) + "*")

        for i in range(n - 1, 0, -1):
            print(" " * (n - i), end="")

            if i == 1:
                print("*")
            else:
                print("*" + " " * (2 * i - 3) + "*")

    elif choice == 26:
        for i in range(n, 0, -1):
            print(" " * (n - i), end="")
            print("*" * (2 * i - 1))

        for i in range(2, n + 1):
            print(" " * (n - i), end="")
            print("*" * (2 * i - 1))

    elif choice == 27:
        numbers = [12, 45, 7, 23, 56, 18, 90]

        large_numbers = []

        for num in numbers:
            if num > 21:
                large_numbers.append(num)

        print("Large numbers:", large_numbers)

    elif choice == 28:
        original_str = "Python"
        reversed_str = ""

        for i in range(len(original_str) - 1, -1, -1):
            reversed_str += original_str[i]

        print("Original:", original_str)
        print("Reversed:", reversed_str)

    else:
        print("Invalid choice!")

    print("\n--------------------------------")