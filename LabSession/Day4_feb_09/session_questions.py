print("Create a Python program with class name SavingsAccount and functions deposit in parent class and addinterest in the child class")

class SavingsAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
            print("Balance:", self.balance)

class InterestAccount(SavingsAccount):
    def addinterest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        print("Interest Added:", interest)
        print("Balance:", self.balance)

obj = InterestAccount(1000)
obj.deposit(500)
obj.addinterest(5)

print("Create a Python program to demonstrate Multilevel Inheritance where final approval comes from Senior Manager")

class Employee:
    def __init__(self, name, empid):
        self.name = name
        self.empid = empid

    def empdetails(self):
        print("Employee:", self.name, self.empid)

    def request_leave(self):
        print("Leave requested by employee")


class Manager(Employee):
    def review_leave(self):
        print("Manager reviewed leave and forwarded to Senior Manager")


class SeniorManager(Manager):
    def final_approve_leave(self):
        print("Senior Manager gave FINAL APPROVAL for leave")


m = SeniorManager("John", 7878)

m.empdetails()
m.request_leave()
m.review_leave()
m.final_approve_leave()


print("1. Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter")

import math

class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        print("Area:", math.pi * self.r * self.r)

    def perimeter(self):
        print("Perimeter:", 2 * math.pi * self.r)

c = Circle(5)
c.area()
c.perimeter()


print("\n2. Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.")

from datetime import date

class Person:
    def __init__(self, name, country, dob_year):
        self.name = name
        self.country = country
        self.dob_year = dob_year

    def age(self):
        print("Age:", date.today().year - self.dob_year)

p = Person("John", "India", 2000)
p.age()


print("\n3. Write a Python program to create a class that represents a shape. Include methods to calculate its area and perimeter. Implement subclasses for circle, triangle, and square.")

class Shape:
    def area(self):
        pass
    def perimeter(self):
        pass

class CircleShape(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        print("Circle Area:", math.pi * self.r * self.r)
    def perimeter(self):
        print("Circle Perimeter:", 2 * math.pi * self.r)

class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        print("Square Area:", self.s * self.s)
    def perimeter(self):
        print("Square Perimeter:", 4 * self.s)

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def area(self):
        s = (self.a + self.b + self.c) / 2
        ar = math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
        print("Triangle Area:", ar)
    def perimeter(self):
        print("Triangle Perimeter:", self.a + self.b + self.c)

cs = CircleShape(4)
sq = Square(5)
tr = Triangle(3,4,5)

cs.area()
sq.area()
tr.area()


print("\n4. Write a python program to create a child class Bus that will inherit all of the variables and methods of the Vehicle class")

class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def show(self):
        print(self.brand, self.speed)

class Bus(Vehicle):
    pass

b = Bus("Volvo", 120)
b.show()


print("\n5. Write a python program to create a Vehicle class without any variables and methods")

class Vehicle:
    pass

v = Vehicle()
print("Vehicle object created:", v)
