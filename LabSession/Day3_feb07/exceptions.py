# Example 1: Basic Exception Handling (Handling divide by zero)

try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 2: Using try, except, else, finally together

try:
    x = int("5")
    y = 10 / x
except ZeroDivisionError:
    print("Zero not allowed")
except ValueError:
    print("Enter valid number")
else:
    print("Result:", y)
finally:
    print("Done")


# Example 3: Handling Multiple Exceptions

try:
    v = int("abc")
    print(v)
except ValueError:
    print("Invalid conversion")
except Exception:
    print("Some error occurred")


# Example 4: Using finally for cleanup (like file closing simulation)

try:
    print("Opening file")
    n = 5 / 1
except Exception:
    print("Error occurred")
finally:
    print("File closed")


# Example 5: Raising Exception Manually

try:
    num = -5
    if num < 0:
        raise ValueError("Number cannot be negative")
except ValueError as e:
    print(e)


# Example 6: Generic Exception Catch

try:
    arr = [1, 2, 3]
    print(arr[5])
except Exception as e:
    print("Error:", e)


# Example 7: User Input Exception Handling

try:
    inp = int("100")
    print("You entered:", inp)
except ValueError:
    print("Invalid input")


# Generic exception
try:
    x = int("abc")
except ValueError:
    print("Value error")
except Exception:
    print("Unknown error")

# real life example
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount

withdraw(1000, 2000)
