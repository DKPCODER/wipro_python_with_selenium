# A dictionary in Python is a built-in data type used to store data in key–value pairs.
# Written using { }
# Keys must be unique and immutable (string, number, tuple)
# Values can be any data type
# Dictionaries are mutable (you can change values)
print("What happens if you try to pop() a key that does not exist? How can you avoid errors?")
# pop(key) → Removes key and returns its value
# popitem() → Removes and returns last inserted key-value pair (tuple)
# del dict[key] → Removes key but returns nothing
dic={
    "name": "Deepak",
    "age": 21,
    "country": "India"
}
popval=dic.pop("name")
print(popval)
res=dic.popitem()
print(res)
del dic["age"]
print(len(dic))

# making dictionary with the help of two list
k=["a","b"]
v=[1,2]
d=dict(zip(k,v))
print(d)

# creation of nested dic
dic={
    "name":"Deepak",
    "Age": 21,
    "Country":"India"
}
di={
    "Raushan":dic
}
print(di)

# uses of get and [] for accessing
d={"a":1}
print(d["a"])
print(d.get("b"))
data = {"name": "Deepak", "age": 22}
# uses of get
print(data.get("name"))      # Deepak
print(data.get("salary"))    # None
print(data.get("salary", 0)) # 0
# use of []
print(data["name"])      # Works
# print(data["salary"])   # ❌ KeyError
print(data.get("salary"))  # ✅ None (safe)




# enumerate() in Python
print("enumerate() in Python")

# enumerate() is used when you want index + value together while looping.

# enumerate(iterable, start=0)
l = ["a","b","c"]

for i,v in enumerate(l):
    print(v,i)

# with dictionary
d={"a":1,"b":2}
for i,(k,v) in enumerate(d.items()):
    print("dictionary" ,i,k,v)

# with file line
path=r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv"
# Raw string (r"") tells Python:->“Treat backslashes as literal characters, not escape sequences.”
with open(path) as f:
    for i,line in enumerate(f,1):
        print(i,line)

# Lambda Expression in Python
# A lambda function is a small anonymous function (function without name).
print("Lambda Expression in Python")

# lambda arguments : expression
add = lambda a,b : a+b
print(add(2,3))
# default argument
f=lambda x,y=2:x+y
print(f(5))

print("with map")
l=[1,2,3]
print(list(map(lambda x:x*x,l)))



print("lambda expression with filter")
l=[1,2,3,4]
print(list(filter(lambda x:x%2==0,l)))

print("lambda expression with reduce")
from functools import reduce
l=[1,2,3,4]
print(reduce(lambda a,b:a+b,l))

# sort tuple list with lambda expression
t=[(2,4),(1,2,3),(3,4,6),(1,2,4,9)]

# print(sorted(key=lambda x:x[1],t))
print("sorting dic with lambda expression")
d={
    "a":1,
    "b":9,
    "d":"Deepak",
    "c":4
}
# print(sorted(d,key=lambda x:d[x]))

print("custom sorting")
l=["pple","kiwi","anana"]
print(sorted(l,key=lambda x:len(x)))


class A:
    def __init__(self, n):
        self.n = n
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i < self.n:
            x = self.i
            self.i += 1
            return x
        else:
            raise StopIteration


a = A(3)

for x in a:
    print(x)

print(" count element using iterate")
l=[1,2,3,4]
it=iter(l)
c=0

try:
    while True:
        next(it)
        c+=1
except StopIteration:
    pass

print(c)
print("iterate 1 to N")
class A:
    def __init__(self,n):
        self.n=n
        self.i=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i<=self.n:
            x=self.i
            self.i+=1
            return x
        raise StopIteration

for x in A(5):
    print(x)
print("iterate even number till n")
class Even:
    def __init__(self,n):
        self.n=n
        self.i=2
    def __iter__(self):
        return self
    def __next__(self):
        if self.i<=self.n:
            x=self.i
            self.i+=2
            return x
        raise StopIteration

for x in Even(10):
    print(x)

# iterate for string
s="abc"
it=iter(s)

print(next(it))
print(next(it))
print("iterate for square till N")
class Sq:
    def __init__(self,n):
        self.n=n
        self.i=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i<=self.n:
            x=self.i*self.i
            self.i+=1
            return x
        raise StopIteration

for x in Sq(5):
    print(x)

# Generator in python
print("Generator in python")
# A generator is a function that returns values one at a time using yield instead of return.
# why generator ?
# Memory efficient
# Lazy evaluation (generate when needed)
# Used for large data processing
def g():
    yield 1
    yield 2
    yield 3

for x in g():
    print(x)

print("using next")
def g():
    yield 10
    yield 20
it=g()
print(next(it))
print(next(it))
# generator expression
print("generator expression")
g=(x*x for x in range(5))
for x in g:
    print(x)

print("equivalent to above")
def gen():
    for x in range(5):
        yield x * x

g = gen()
for i in g:
    print(i)

# it = iter(g)
# while True:
#     try:
#         x = next(it)
#         print(x)
#     except StopIteration:
#         break
print("fibonaci number")
def fib(n):
    a,b=0,1
    # _ means:Loop variable not used”
    for _ in range(n):
        yield a
        a,b=b,a+b

for x in fib(6):
    print(x)


print("Exception in python")
# Exception = Error that occurs during program execution.
# Python uses try–except to handle errors and prevent program crash.

# try:
#     # risky code
# except:
#     # handle error

try:
    x=10/0
except:
    print("Error occurred")

print("else block")
# else → if no error
try:
    x=10/2
except:
    print("error")
else:
    print(x)

print("finally block")
# always run
try:
    x=10/2
finally:
    print("done")

print("Types of exception")
# 9. ValueError
try:
    int("abc")
except ValueError as d:
    print("ValueError:", d)


# 10. TypeError
try:
    "2" + 2
except TypeError as e:
    print("TypeError:", e)


# 11. IndexError
try:
    l = [1]
    print(l[5])
except IndexError as e:
    print("IndexError:", e)


# 12. KeyError
try:
    d = {"a": 1}
    print(d["b"])
except KeyError as e:
    print("KeyError:", e)


# 13. ZeroDivisionError
try:
    10 / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)


# 14. FileNotFoundError
try:
    open(r"data.exe")
    # with open(path):
    #     for line in enumerate(path):
    #         print(line)

except FileNotFoundError as e:
    print("FileNotFoundError:", e)


print("withdraw function")

#

def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if amount == 0:
        raise ValueError("Amount cannot be zero")
    if amount > balance:
        raise ValueError("Insufficient balance")
    balance -= amount
    return balance
balance = 1000
try:
    amount = int(input("Enter withdraw amount: "))
    balance = withdraw(balance, amount)
    print("Remaining Balance:", balance)
except ValueError as e:
    print("Error:", e)
finally:
    print("Transaction Completed")



def f(x):
    x=20

a=10
f(a)
print(a)

#
def list_example(lst):
    lst.append(100)
def tuple_example(tpl):
    tpl = (10, 20, 30)
def set_example(st):
    st.add(100)
def dict_example(d):
    d["age"] = 30
l = [1, 2, 3]
list_example(l)
print("List:", l)

t = (1, 2, 3)
tuple_example(t)
print("Tuple:", t)

s = {1, 2, 3}
set_example(s)
print("Set:", s)

d = {"age": 20}
dict_example(d)
print("Dictionary:", d)


