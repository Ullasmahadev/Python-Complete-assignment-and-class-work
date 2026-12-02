print("Enter number of elements:")
N = int(input())

print("Enter array elements:")
arr = list(map(int, input().split()))

# Bubble Sort
for i in range(N):
    for j in range(N - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted array:")
for i in range(N):
    print(arr[i])