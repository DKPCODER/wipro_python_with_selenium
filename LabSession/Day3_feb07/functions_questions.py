
# 1.Write a Python function to sum all the numbers in a list.

def sumlis(lis):
    s=0
    for i in range(len(lis)):
        s+=lis[i]
    return s

print(sumlis([1,2,3,4,5]))

# Write a Python function to find the maximum of three numbers.

def max3(a,b,c):
    m=a
    if b>m:
        m=b
    if c>m:
        m=c
    return m

print(max3(10,25,15))
