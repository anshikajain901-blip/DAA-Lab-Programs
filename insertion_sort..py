Question5
Write a Python program to implement Insertion Sort to sort a list of elements in ascending order.
    
# Insertion Sort

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


arr = [12, 11, 13, 5, 6]

print("Original List:", arr)
print("Sorted List:", insertion_sort(arr))
