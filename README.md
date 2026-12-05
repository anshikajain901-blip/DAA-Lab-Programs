# Design and Analysis of Algorithms (DAA) - Laboratory File

| | |
|---|---|
| **Name** | Anshika Jain |
| **Enrollment No.** | 240085 |
| **Batch** | A1 |
| **Subject** | DAA Laboratory File |

---

## Index

| Prog. No. | Program Name | File |
|:-:|---|---|
| 1 | Linear Search | `linear_search.py` |
| 2 | Binary Search | `binary_search.py` |
| 3 | Bubble Sort | `bubble_sort.py` |
| 4 | Selection Sort | `selection_sort.py` |
| 5 | Insertion Sort | `insertion_sort.py` |
| 6 | Merge Sort | `merge_sort.py` |
| 7 | Quick Sort | `quick_sort.py` |
| 8 | Factorial | `factorial.py` |
| 9 | Fibonacci Series | `fibonacci.py` |
| 10 | Fibonacci using DP with Recursion (Memoization) | `dp_recursion.py` |
| 11 | 0/1 Knapsack using Dynamic Programming | `dynamic_programming.py` |
| 12 | Prim's Algorithm | `prims_algorithm.py` |
| 13 | Warshall (Floyd-Warshall) Algorithm | `warshall_algorithm.py` |
| 14 | Time Complexity Graph | `time_complexity_graph.py` |
| 15 | Space Complexity Graph | `space_complexity_graph.py` |

---

## Program 1: Linear Search

**File:** `linear_search.py`

**Description:** Searches an element by checking every element one by one.

**Time Complexity:** Best O(1), Worst/Average O(n)  
**Space Complexity:** O(1)

### Code

```python
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

arr = [12, 45, 7, 23, 89, 34, 56]
key = 23
print("Array:", arr)
print("Element to search:", key)
pos = linear_search(arr, key)
if pos != -1:
    print(f"Element found at index {pos} (position {pos + 1})")
else:
    print("Element not found")
```

### Output

```
Array: [12, 45, 7, 23, 89, 34, 56]
Element to search: 23
Element found at index 3 (position 4)
```

---

## Program 2: Binary Search

**File:** `binary_search.py`

**Description:** Searches a sorted array by repeatedly halving the search range.

**Time Complexity:** Best O(1), Worst/Average O(log n)  
**Space Complexity:** O(1)

### Code

```python
def binary_search(arr, key):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

arr = [5, 12, 23, 34, 45, 56, 78, 89]
key = 56
print("Sorted array:", arr)
print("Element to search:", key)
pos = binary_search(arr, key)
if pos != -1:
    print(f"Element found at index {pos} (position {pos + 1})")
else:
    print("Element not found")
```

### Output

```
Sorted array: [5, 12, 23, 34, 45, 56, 78, 89]
Element to search: 56
Element found at index 5 (position 6)
```

---

## Program 3: Bubble Sort

**File:** `bubble_sort.py`

**Description:** Repeatedly swaps adjacent elements that are out of order.

**Time Complexity:** Best O(n), Worst/Average O(n^2)  
**Space Complexity:** O(1)

### Code

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

arr = [64, 34, 25, 12, 22, 11, 90]
print("Original array:", arr)
print("Sorted array  :", bubble_sort(arr))
```

### Output

```
Original array: [64, 34, 25, 12, 22, 11, 90]
Sorted array  : [11, 12, 22, 25, 34, 64, 90]
```

---

## Program 4: Selection Sort

**File:** `selection_sort.py`

**Description:** Selects the minimum element from the unsorted part and places it at the front.

**Time Complexity:** O(n^2) in all cases  
**Space Complexity:** O(1)

### Code

```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

arr = [64, 25, 12, 22, 11, 90, 5]
print("Original array:", arr)
print("Sorted array  :", selection_sort(arr))
```

### Output

```
Original array: [64, 25, 12, 22, 11, 90, 5]
Sorted array  : [5, 11, 12, 22, 25, 64, 90]
```

---

## Program 5: Insertion Sort

**File:** `insertion_sort.py`

**Description:** Inserts each element into its correct position in the sorted part.

**Time Complexity:** Best O(n), Worst/Average O(n^2)  
**Space Complexity:** O(1)

### Code

```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

arr = [12, 11, 13, 5, 6, 40, 1]
print("Original array:", arr)
print("Sorted array  :", insertion_sort(arr))
```

### Output

```
Original array: [12, 11, 13, 5, 6, 40, 1]
Sorted array  : [1, 5, 6, 11, 12, 13, 40]
```

---

## Program 6: Merge Sort

**File:** `merge_sort.py`

**Description:** Divide and conquer: splits the array, sorts halves and merges them.

**Time Complexity:** O(n log n) in all cases  
**Space Complexity:** O(n)

### Code

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

arr = [38, 27, 43, 3, 9, 82, 10]
print("Original array:", arr)
print("Sorted array  :", merge_sort(arr))
```

### Output

```
Original array: [38, 27, 43, 3, 9, 82, 10]
Sorted array  : [3, 9, 10, 27, 38, 43, 82]
```

---

## Program 7: Quick Sort

**File:** `quick_sort.py`

**Description:** Divide and conquer: partitions around a pivot and sorts each part.

**Time Complexity:** Best/Average O(n log n), Worst O(n^2)  
**Space Complexity:** O(log n)

### Code

```python
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

arr = [10, 7, 8, 9, 1, 5, 3]
print("Original array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array  :", arr)
```

### Output

```
Original array: [10, 7, 8, 9, 1, 5, 3]
Sorted array  : [1, 3, 5, 7, 8, 9, 10]
```

---

## Program 8: Factorial

**File:** `factorial.py`

**Description:** Computes n! using recursion and iteration.

**Time Complexity:** O(n)  
**Space Complexity:** O(n) recursive, O(1) iterative

### Code

```python
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

n = 6
print(f"Factorial of {n} (recursive) = {factorial_recursive(n)}")
print(f"Factorial of {n} (iterative) = {factorial_iterative(n)}")
```

### Output

```
Factorial of 6 (recursive) = 720
Factorial of 6 (iterative) = 720
```

---

## Program 9: Fibonacci Series

**File:** `fibonacci.py`

**Description:** Generates the Fibonacci series using recursion and iteration.

**Time Complexity:** Recursive O(2^n), Iterative O(n)  
**Space Complexity:** Recursive O(n), Iterative O(n)

### Code

```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

def fib_iterative(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series

n = 10
print(f"First {n} Fibonacci numbers (iterative):", fib_iterative(n))
print("Same series (recursive):", [fib_recursive(i) for i in range(n)])
```

### Output

```
First 10 Fibonacci numbers (iterative): [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
Same series (recursive): [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

---

## Program 10: Fibonacci using DP with Recursion (Memoization)

**File:** `dp_recursion.py`

**Description:** Top-down dynamic programming: stores already computed results to avoid repeated calls.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)

### Code

```python
# Fibonacci using recursion with memoization (top-down DP)
memo = {}
calls = 0

def fib(n):
    global calls
    calls += 1
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

n = 30
print(f"Fibonacci({n}) = {fib(n)}")
print("Total function calls with memoization:", calls)
print("Calls needed by plain recursion      : 2692537")
```

### Output

```
Fibonacci(30) = 832040
Total function calls with memoization: 59
Calls needed by plain recursion      : 2692537
```

---

## Program 11: 0/1 Knapsack using Dynamic Programming

**File:** `dynamic_programming.py`

**Description:** Bottom-up DP table to find the maximum value that fits in a knapsack.

**Time Complexity:** O(n x W)  
**Space Complexity:** O(n x W)

### Code

```python
# 0/1 Knapsack using bottom-up Dynamic Programming
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]],
                               dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]
    # find the chosen items
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i)
            w -= weights[i - 1]
    return dp[n][capacity], chosen[::-1]

weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
capacity = 7
best, items = knapsack(weights, values, capacity)
print("Weights :", weights)
print("Values  :", values)
print("Capacity:", capacity)
print("Maximum value =", best)
print("Items selected (item numbers):", items)
```

### Output

```
Weights : [1, 3, 4, 5]
Values  : [1, 4, 5, 7]
Capacity: 7
Maximum value = 9
Items selected (item numbers): [2, 3]
```

---

## Program 12: Prim's Algorithm

**File:** `prims_algorithm.py`

**Description:** Greedy algorithm to find the Minimum Spanning Tree of a weighted graph.

**Time Complexity:** O(V^2)  
**Space Complexity:** O(V)

### Code

```python
# Prim's Algorithm - Minimum Spanning Tree (adjacency matrix)
INF = float('inf')

def prims(graph):
    n = len(graph)
    selected = [False] * n
    key = [INF] * n
    parent = [-1] * n
    key[0] = 0
    for _ in range(n):
        u = min((v for v in range(n) if not selected[v]), key=lambda v: key[v])
        selected[u] = True
        for v in range(n):
            if graph[u][v] and not selected[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u
    print("Edge \tWeight")
    total = 0
    for i in range(1, n):
        print(f"{parent[i]} - {i} \t{graph[i][parent[i]]}")
        total += graph[i][parent[i]]
    print("Total weight of MST =", total)

graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0],
]
prims(graph)
```

### Output

```
Edge 	Weight
0 - 1 	2
1 - 2 	3
0 - 3 	6
1 - 4 	5
Total weight of MST = 16
```

---

## Program 13: Warshall (Floyd-Warshall) Algorithm

**File:** `warshall_algorithm.py`

**Description:** Finds shortest paths between all pairs of vertices.

**Time Complexity:** O(V^3)  
**Space Complexity:** O(V^2)

### Code

```python
# Floyd-Warshall: all-pairs shortest paths
INF = 99999

def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

graph = [
    [0, 3, INF, 7],
    [8, 0, 2, INF],
    [5, INF, 0, 1],
    [2, INF, INF, 0],
]
result = floyd_warshall(graph)
print("Shortest distance matrix:")
for row in result:
    print("  ".join("INF" if x == INF else f"{x:3}" for x in row))
```

### Output

```
Shortest distance matrix:
  0    3    5    6
  5    0    2    3
  3    6    0    1
  2    5    7    0
```

---

## Program 14: Time Complexity Graph

**File:** `time_complexity_graph.py`

**Description:** Plots growth of O(1), O(log n), O(n), O(n log n), O(n^2) and O(2^n).

### Code

```python
import math
import matplotlib.pyplot as plt

n = list(range(1, 21))
curves = {
    "O(1)":        [1 for _ in n],
    "O(log n)":    [math.log2(x) for x in n],
    "O(n)":        [x for x in n],
    "O(n log n)":  [x * math.log2(x) for x in n],
    "O(n^2)":      [x ** 2 for x in n],
    "O(2^n)":      [2 ** x for x in n],
}

print(f"{'n':>3} {'O(1)':>6} {'O(log n)':>9} {'O(n)':>6} {'O(n log n)':>11} {'O(n^2)':>7} {'O(2^n)':>9}")
for x in [1, 2, 4, 8, 10, 16, 20]:
    print(f"{x:>3} {1:>6} {math.log2(x):>9.2f} {x:>6} {x*math.log2(x):>11.2f} {x**2:>7} {2**x:>9}")

plt.figure(figsize=(8, 5))
for label, y in curves.items():
    plt.plot(n, y, label=label)
plt.ylim(0, 450)
plt.xlabel("Input size (n)")
plt.ylabel("Number of operations")
plt.title("Time Complexity Growth")
plt.legend()
plt.grid(True)
plt.savefig("time_complexity_graph.png", dpi=120)
plt.show()
```

### Output

```
  n   O(1)  O(log n)   O(n)  O(n log n)  O(n^2)    O(2^n)
  1      1      0.00      1        0.00       1         2
  2      1      1.00      2        2.00       4         4
  4      1      2.00      4        8.00      16        16
  8      1      3.00      8       24.00      64       256
 10      1      3.32     10       33.22     100      1024
 16      1      4.00     16       64.00     256     65536
 20      1      4.32     20       86.44     400   1048576
```

![Time Complexity Graph](time_complexity_graph.png)

---

## Program 15: Space Complexity Graph

**File:** `space_complexity_graph.py`

**Description:** Plots space growth of common algorithms.

### Code

```python
import math
import matplotlib.pyplot as plt

n = list(range(1, 21))
curves = {
    "Bubble/Selection/Insertion Sort - O(1)": [1 for _ in n],
    "Quick Sort - O(log n)":                  [math.log2(x) for x in n],
    "Merge Sort / Factorial - O(n)":          [x for x in n],
    "Floyd-Warshall / Prim's - O(n^2)":       [x ** 2 for x in n],
}

print(f"{'n':>3} {'O(1)':>6} {'O(log n)':>9} {'O(n)':>6} {'O(n^2)':>7}")
for x in [1, 2, 4, 8, 10, 16, 20]:
    print(f"{x:>3} {1:>6} {math.log2(x):>9.2f} {x:>6} {x**2:>7}")

plt.figure(figsize=(8, 5))
for label, y in curves.items():
    plt.plot(n, y, label=label)
plt.xlabel("Input size (n)")
plt.ylabel("Extra memory units")
plt.title("Space Complexity of Algorithms")
plt.legend()
plt.grid(True)
plt.savefig("space_complexity_graph.png", dpi=120)
plt.show()
```

### Output

```
  n   O(1)  O(log n)   O(n)  O(n^2)
  1      1      0.00      1       1
  2      1      1.00      2       4
  4      1      2.00      4      16
  8      1      3.00      8      64
 10      1      3.32     10     100
 16      1      4.00     16     256
 20      1      4.32     20     400
```

![Space Complexity Graph](space_complexity_graph.png)

---
