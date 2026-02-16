def square():
     return [1,2,3,4,]

print(square())

def count():

    yield 1

    yield 2

    yield 3

    yield 4


res=count()
print(next(res))
print(next(res))
print(next(res))