#
# ================= LAMBDA + INBUILT FUNCTIONS IN PYTHON =================
#
# Lambda Function:
# • Anonymous (no name) function
# • Used for short one-line operations
# • Syntax → lambda arguments : expression
#
# Mostly Used With Inbuilt Functions:
# • max()
# • min()
# • map()
# • filter()
# • sorted()
# • reduce()
#
# ========================================================================


# -------- 1️⃣ Lambda with max() --------
# max() returns maximum value
# key = lambda decides comparison logic

mx = max(10, 20, key=lambda x: x)
print("Max:", mx)


# -------- 2️⃣ Lambda with min() --------
# min() returns minimum value

mn = min(10, 20, key=lambda x: x)
print("Min:", mn)


# -------- 3️⃣ Lambda with map() --------
# map() applies function to each element

a = [1, 2, 3, 4]

res_map = list(map(lambda x: x * 2, a))
print("Map (x*2):", res_map)


# -------- 4️⃣ Lambda with filter() --------
# filter() selects elements based on condition

a = [1, 2, 3, 4, 5, 6]

res_filter = list(filter(lambda x: x % 2 == 0, a))
print("Filter (Even):", res_filter)


# -------- 5️⃣ Lambda with sorted() --------
# sorted() sorts data
# key decides sorting rule

a = [(1, 3), (2, 1), (4, 2)]

res_sorted = sorted(a, key=lambda x: x[1])
print("Sorted by 2nd value:", res_sorted)


# -------- 6️⃣ Lambda with reduce() --------
# reduce() applies operation cumulatively
# Need to import from functools

from functools import reduce

a = [1, 2, 3, 4]

res_reduce = reduce(lambda x, y: x + y, a)
print("Reduce (Sum):", res_reduce)


# ================= IMPORTANT NOTES =================
#
# Lambda Used When:
# • Small function needed once
# • Cleaner code for map/filter/sorted
#
# Lambda Limitations:
# • Only one expression allowed
# • Cannot contain statements (loops, assignments)
#
# ===================================================
status=["pass","fail","pass","fail"]

failed = list(filter(lambda x: x == "pass", status))

print(failed)


# This program shows how to use filter() in real simple way.
# We will:
# 1. Filter positive numbers from list
# 2. Filter non empty strings from list


# -----
nums = [-5, 10, -3, 7, 0, 2]

pos = list(filter(lambda x: x > 0, nums))

print("Positive numbers are:", pos)



data = ["hello", "", "world", "", "python"]

non_empty = list(filter(lambda x: x != "", data))

print("Non empty strings are:", non_empty)


# filter(None, list) removes empty / false values

non_empty2 = list(filter(None, data))

print("Non empty using shortcut:", non_empty2)





a = [10,20,30,40,50]
# multiple bby reduce
mul = reduce(lambda x, y: x * y, a)
print(mul)
mx = reduce(lambda x, y: x if x > y else y, a)
print("Maximum:", mx)


# Find minimum value from list using reduce()
mn = reduce(lambda x, y: x if x < y else y, a)
print("Minimum:", mn)



