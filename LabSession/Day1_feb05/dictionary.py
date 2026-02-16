dictionary={
    "india":"hindi",
    "china": "chinese",
    "Russia": "Russian"
}
print(dictionary)
# ================= DICTIONARY IN PYTHON =================
#
# Dictionary is a built-in data type in Python used to store data in key : value pairs.
#
# Keys:
# • Must be unique
# • Must be immutable (string, int, tuple)
#
# Values:
# • Can be any data type
#
# Properties:
# • Mutable (can change after creation)
# • Fast lookup (Average time complexity O(1))
# • Uses hashing internally
#
# Common Uses:
# • Storing structured data
# • Counting frequency
# • Fast searching and mapping
#
# Important Points:
# • Duplicate keys are not allowed
# • If duplicate key is given, last value is stored
# • Supports nested dictionaries
#
# Time Complexity (Average Case):
# • Access → O(1)
# • Insert → O(1)
# • Delete → O(1)
#
# =======================================================


# --------- CODE PART (UNCOMMENTED) ---------

d = {"name": "Deepak", "age": 21, "city": "Kolkata"}

print(d["name"])

d["age"] = 22
d["country"] = "India"

print(d)

for k, v in d.items():
    print(k, v)

print("name" in d)

print(len(d))


# 1️⃣ Write a Python program to create a dictionary with 5 key-value pairs and print it.

dic={
     "one":1,
    "two":2,
    "three":3,
    "four":4,
    "five":5
}
print(dic)
del dic["one"]
print(dic)

# 2️⃣ Write a Python program to access a value using a key from a dictionary.
print(dic["two"])

# 3️⃣ Write a Python program to check whether a key exists in a dictionary.
print("one" in dic)
lis=(1,2,3,4);
dic={
    lis:2
}
print(dic)

dic.pop(lis)
print(lis in dic)

a=[1,2,3,1,1,2,2]
dic={}
for i in range(len(a)):
    x=a[i]
    if x in dic:
        dic[x]+=1
    else:
        dic[x]=1
print(dic[1])
# 6️⃣ Write a Python program to update a dictionary using a list of tuples.


dic = {}

lis = [(1,2), (3,4), (5,6)]
dic.update(lis)


print(dic)


# 7️⃣ Write a Python program to update a dictionary using keyword arguments.
#
# 8️⃣ Write a Python program to update dictionary values inside a loop.

lis=[(1,2),(2,3),(3,4)]
dic={}


# 9️⃣ Write a Python program to update one dictionary using another dictionary.
#
# 🔟 Write a Python program to check dictionary before and after using update().