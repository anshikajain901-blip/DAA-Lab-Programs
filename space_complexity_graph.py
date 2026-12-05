Question10
Write a Python program to plot a graph representing the space complexity of an algorithm for different input sizes using Matplotlib.
 
# Space Complexity Graph

import matplotlib.pyplot as plt

n = [10, 20, 30, 40, 50]

# Space complexity O(n)
space = [10, 20, 30, 40, 50]

plt.plot(n, space, marker='o')

plt.xlabel("Input Size (n)")
plt.ylabel("Space Used")
plt.title("Space Complexity Graph - O(n)")

plt.grid(True)
plt.show()
