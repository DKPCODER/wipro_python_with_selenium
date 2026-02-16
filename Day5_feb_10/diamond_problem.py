class A:
    def show(self):
        print("Class A show method")

class B(A):
    def show(self):
        print("Class B show method")

class C(A):
    def show(self):
        print("Class C show method")

class D(B, C):
    def show(self):
        print("I am D")

d = D()
d.show()

print(D.mro())


class A:
    def show(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")
        super().show()

class C(A):
    def show(self):
        print("Class C")
        super().show()

class D(B, C):
    def show(self):
        print("Class D")
        super().show()

d = D()
d.show()

print(D.mro())

