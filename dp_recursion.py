Question15
Write a Python program to find the nth Fibonacci number using Dynamic Programming with Recursion (Memoization).

# Dynamic Programming using Recursion (Memoization)

def fibonacci(n, dp):
    if n <= 1:
        return n

    if dp[n] != -1:
        return dp[n]

    dp[n] = fibonacci(n - 1, dp) + fibonacci(n - 2, dp)
    return dp[n]


n = int(input("Enter a number: "))

dp = [-1] * (n + 1)

print("Fibonacci Number:", fibonacci(n, dp))
