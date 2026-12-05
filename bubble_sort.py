Question
Write a Python program to implement Bubble Sort to sort a list of elements in ascending order.
    
# Bubble Sort

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


arr = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", arr)
print("Sorted List:", bubble_sort(arr))
