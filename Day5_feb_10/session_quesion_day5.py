print("Lab 1: Method Overriding with Inheritance")

class Employee:
    def calculate_salary(self):
        return 30000

class Manager(Employee):
    def calculate_salary(self):
        return 30000 + 10000

e = Employee()
e = Manager()
print(e.calculate_salary())


print("\nLab 2: Polymorphism Using Function Arguments")

class Dog:
    def speak(self):
        print("Dog")

class Cat:
    def speak(self):
        print("Cat")

class Cow:
    def speak(self):
        print("Cow")

def animal_sound(o):
    o.speak()

animal_sound(Dog())
animal_sound(Cat())
animal_sound(Cow())


print("\nLab 3: Multilevel Inheritance with Polymorphism")

class Vehicle:
    def fuel_type(self):
        print("Fuel")

class Car(Vehicle):
    def fuel_type(self):
        print("Diesel")

class ElectricCar(Car):
    def fuel_type(self):
        print("Battery")

v = Vehicle()
c = Car()
e = ElectricCar()

v.fuel_type()
c.fuel_type()
e.fuel_type()


print("\nLab 4: Operator Overloading")

class BankAccount:
    def __init__(self, b):
        self.b = b

    def __add__(self, o):
        return BankAccount(self.b + o.b)

    def __gt__(self, o):
        return self.b > o.b

    def __str__(self):
        return str(self.b)

a1 = BankAccount(5000)
a2 = BankAccount(3000)

print(a1 + a2)
print(a1 > a2)


print("\nLab 6: Multiple Inheritance and MRO")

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


print("\nLab 7: Polymorphism with Exception Handling")

class Calculator:
    def divide(self, a, b):
        return a / b

class SafeCalculator(Calculator):
    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Cannot divide by zero"

c = Calculator()
s = SafeCalculator()

print(s.divide(10, 2))
print(s.divide(10, 0))


print("\nLab 8: Real-Time Payment System")

class Payment:
    def pay(self, amt):
        print("Processing Payment:", amt)

class CreditCard(Payment):
    def pay(self, amt):
        print("Credit Card Payment:", amt)

class UPI(Payment):
    def pay(self, amt):
        print("UPI Payment:", amt)

class NetBanking(Payment):
    def pay(self, amt):
        print("NetBanking Payment:", amt)

def process(p, amt):
    p.pay(amt)

process(CreditCard(), 1000)
process(UPI(), 500)
process(NetBanking(), 2000)
