#print a pattern of reverse pyramid of stars
for i in range(4, 0, -1):
    for j in range(1, 5 - i):
        print(" ", end="")
    for k in range(1, i + 1):
        print(" *", end="")
    print()