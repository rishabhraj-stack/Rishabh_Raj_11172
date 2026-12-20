# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])
def recursive_binary_search(values, target, low=0, high=None):
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)
def add(a, b=0):
    global operations; operations += 1; return a + b
def describe(value, *, label="Value"):
    return f"{label}: {value}"
def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared_discounted = list(map(lambda x: round(x * x * 0.90, 2), evens))
    return clean, evens, squared_discounted
def main():
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive sum  4 Binary search  5 Data pipeline  6 Scope/demo  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                n = int(input("n (0-20): ")); print([fib(i) for i in range(n)]) if 0 <= n <= 20 else print("Use 0 to 20.")
            elif choice == "2":
                n = int(input("n (0-900): ")); print(factorial(n)) if 0 <= n <= 900 else print("Use 0 to 900.")
            elif choice == "3":
                nums = list(map(int, input("Integers separated by spaces: ").split())); print("Sum:", recursive_sum(nums))
            elif choice == "4":
                nums = sorted(map(int, input("Sorted/search values (space-separated): ").split())); target = int(input("Target: ")); print("Index:", recursive_binary_search(nums, target))
            elif choice == "5":
                nums = list(map(float, input("Numbers separated by spaces: ").split())); print("Clean, evens, squared with 10% reduction:", pipeline(nums))
            elif choice == "6":
                print(describe(add(10, b=5), label="Addition result")); print("Global operation count:", operations)
            else: print("Invalid choice; try again.")
        except ValueError as error: print("Invalid input:", error)
if __name__ == "__main__": main()
