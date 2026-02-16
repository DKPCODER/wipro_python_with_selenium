# custom iterator that prints numbers from 1 to 5
class OneToFive:
    def __init__(self):
        self.x = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.x <= 5:
            val = self.x
            self.x += 1
            return val
        raise StopIteration

print("1 to 5 iterator")
for i in OneToFive():
    print(i)


# iterator class that returns next even number
class EvenIterator:
    def __init__(self):
        self.x = 2
    def __iter__(self):
        return self
    def __next__(self):
        val = self.x
        self.x += 2
        return val

print("\nNext even numbers")
e = EvenIterator()
for _ in range(5):
    print(next(e))


# demonstrating __iter__ and __next__
print("\n__iter__ and __next__ demo")
obj = OneToFive()
it = iter(obj)
print(next(it))
print(next(it))
print(next(it))


# generator to generate numbers from 1 to N
def gen_n(n):
    for i in range(1, n+1):
        yield i

print("\nGenerator 1 to N")
for i in gen_n(5):
    print(i)


# generator to generate even numbers only
def gen_even(n):
    for i in range(2, n+1, 2):
        yield i

print("\nEven generator")
for i in gen_even(10):
    print(i)

path = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv"
# generator to read file line by line
path = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv"

def read_file(path):
    try:
        with open(path) as f:
            for line in f:
                yield line.strip()
    except:
        yield "file not found"


print("File content line by line")

for line in read_file(path):
    print(line)




# generator for fibonacci series
def fib(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a,b = b,a+b

print("\nFibonacci generator")
for i in fib(7):
    print(i)


# generator that simulates retry attempts (max 3 tries)
def retry():
    for i in range(1,4):
        yield "Attempt " + str(i)

print("\nRetry generator")
for i in retry():
    print(i)
