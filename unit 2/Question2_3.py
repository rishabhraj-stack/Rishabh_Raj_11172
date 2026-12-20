# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math
class NegativeSqrtError(Exception): pass
def calculate(choice, value, second=None):
    if choice == "1": return value + second
    if choice == "2": return value - second
    if choice == "3": return value * second
    if choice == "4": return value / second
    if choice == "5": return value ** second
    if choice == "6":
        if value < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if choice == "7": return math.log(value)
    if choice == "8": return math.sin(math.radians(value))
    if choice == "9": return math.cos(math.radians(value))
    raise ValueError("Unknown operation")
def main():
    history = []
    menu = "1 Add  2 Subtract  3 Multiply  4 Divide  5 Power  6 Square root  7 Natural log  8 sin(degrees)  9 cos(degrees)  0 Exit"
    while True:
        print("\n" + menu)
        choice = input("Choice: ").strip()
        if choice == "0": break
        try:
            a = float(input("First value: "))
            b = float(input("Second value (only for 1-5): ")) if choice in "12345" else None
            result = calculate(choice, a, b)
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
            print("Calculation error:", error)
        else:
            print("Result:", result); history.append((choice, a, b, result))
        finally:
            print("Audit: calculation attempt completed.")
    print("\nValid calculation history:")
    for item in history: print(item)
if __name__ == "__main__": main()
