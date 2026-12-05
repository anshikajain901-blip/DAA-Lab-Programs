Question11
Write a Python program to plot a graph representing the time complexity of an algorithm for different input sizes using Matplotlib.
 
# Time Complexity Graph

import matplotlib.pyplot as plt

n = [10, 20, 30, 40, 50]

# Time complexity O(n)
time = [10, 20, 30, 40, 50]

plt.plot(n, time, marker='o')

plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time")
plt.title("Time Complexity Graph - O(n)")

plt.grid(True)
plt.show()

