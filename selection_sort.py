Question9
Write a Python program to implement Selection Sort to sort a list of elements in ascending order.

# Selection Sort

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


arr = [64, 25, 12, 22, 11]

print("Original List:", arr)
print("Sorted List:", selection_sort(arr))
