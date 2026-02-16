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
# 1 2 3 100

t = (1, 2, 3)
tuple_example(t)
print("Tuple:", t)
#
s = {1, 2, 3}
set_example(s)
print("Set:", s)

d = {"age": 20}
dict_example(d)
print("Dictionary:", d)


from functools import reduce
print(reduce(lambda x, y: x * y, [1, 2, 3, 4], 2))
class A:
    l=[1,2,3]
    def show(self):
        print("I am Deepak")

b=A()
b.show()
