

def printformat():
     print("Hello Mushkan")

print(printformat())

def squ(x):
    result=x*x
    return result


print("square", squ(3))

def func_pass():
    pass
func_pass()

def call(a,b):
    return a-b,b-a,a+b

print(call(6,7))

def areaofrec(a,b):

    return a*b
def areaofsquare(a):

    return a*a


value=areaofsquare(4)
print(areaofrec(value,value))

def evennumber(lis):
    li=[]
    j=0
    for i in range(len(lis)):
        if lis[i]%2==0:
            li.append(lis[i])
    return li

print(evennumber([1,2,3,4,4,5]))

def even(limit):
    lis=[]
    for i in range(2, limit + 1, 2):
        lis.append(i)
    return lis
print(even(17))
