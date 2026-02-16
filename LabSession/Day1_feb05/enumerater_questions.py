# Q1

print(list(enumerate(['a','b','c'])))


# Q2
# for i, v in enumerate([10, 20, 30])

for i,v in enumerate([10,20,30]):
    print(i,v)


# Q3
# Print index + value starting index from 1
colors=['red','green','blue']
for i,v in enumerate(colors,start=1):
    print(i,v)


# Q4

print(list(enumerate("PYTHON",start=1)))


# Q5
# Find index of 50

nums=[10,20,30,40,50,60]
for i,v in enumerate(nums):
    if v==50:
        print(i)


# Q6
# enumerate(range(10,60,10))

for i,n in enumerate(range(10,60,10)):
    print(i,n)


# Q7
# Convert range(len(data)) loop into enumerate loop
data=[5,6,7]
for i,v in enumerate(data):
    print(i,v)


# Q8

items=['a','b','c']
for i in enumerate(items):
    print(i)


# Q9
# list(enumerate([], start=5))
# Output: []
print(list(enumerate([],start=5)))


# Q10

for i,v in enumerate([100,200,300],start=-1):
    print(i,v)


# Q11
# i, v = enumerate(['x','y','z'])

ab=['x','y','z']
v=enumerate(ab)
next(v)
i,v=next(v)
print(i,v)



# Q12

data=['a','b','c']
print(list(enumerate(data)))
print(list(enumerate(data,start=1)))
