#take numbers as input until user enters 0 and print their sum
total = 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total += num
print("Sum of the numbers is:", total)

#take numbers as input until user enters 0 and print their sum without using boolean variable
