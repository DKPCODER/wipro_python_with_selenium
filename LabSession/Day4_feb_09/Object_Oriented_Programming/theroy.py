class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")
        super().show()

class C(A):
    def show(self):
        print("C")
        super().show()

class D(C,B):
    def show(self):
        print("D")
        super().show()
# Object Creation
obj = D()

# Calling Method
obj.show()

# Printing MRO
print("MRO Order:")
print(D.mro())
