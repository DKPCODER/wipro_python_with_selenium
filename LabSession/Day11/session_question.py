print("\nCreate a Car class with attributes brand, model, price")

class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

car = Car("Tesla", "Model S", 80000)
print(car.brand, car.model, car.price)



print("\nCreate a Student class with method get_grade() based on marks")

class Student:
    def __init__(self, marks):
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90: return "A"
        elif self.marks >= 75: return "B"
        elif self.marks >= 50: return "C"
        else: return "Fail"

s = Student(85)
print("Grade:", s.get_grade())



print("\nCreate a BankAccount class with deposit() and withdraw() methods")

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient Balance")

acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)
print("Balance:", acc.balance)



print("\nWrite a class Employee that initializes name, id, salary using __init__")

class Employee:
    def __init__(self, name, id, salary):
        self.name = name
        self.id = id
        self.salary = salary

e = Employee("Deepak", 101, 50000)
print(e.name, e.id, e.salary)



print("\nCreate a class that counts how many objects are created")

class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1

Counter()
Counter()
Counter()
print("Objects created:", Counter.count)



print("\nCreate a class Company with a class variable company_name")

class Company:
    company_name = "Wipro"

print(Company.company_name)



print("\nImplement a static method to validate email format")

class Validator:
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

print(Validator.validate_email("abc@gmail.com"))



print("\nInheritance: Create a base class Vehicle and derived class Bike")

class Vehicle:
    def start(self):
        return "Vehicle Started"

class Bike(Vehicle):
    def ride(self):
        return "Bike Riding"

b = Bike()
print(b.start(), b.ride())



print("\nMultilevel inheritance Person -> Employee -> Manager")

class Person:
    def info(self):
        return "Person"

class Employee2(Person):
    def info(self):
        return super().info() + " -> Employee"

class Manager(Employee2):
    def info(self):
        return super().info() + " -> Manager"

print(Manager().info())



print("\nOverride a method in child class and call parent method using super()")

class Parent:
    def show(self):
        return "Parent Method"

class Child(Parent):
    def show(self):
        return super().show() + " -> Child Method"

print(Child().show())



print("\nEncapsulation: Create a class BankAccount with private balance")

class BankAccount2:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount

ba = BankAccount2(5000)
ba.set_balance(7000)
print(ba.get_balance())



print("\nPrevent negative salary using property decorators")

class Worker:
    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self._salary = value

w = Worker(20000)
w.salary = 30000
print(w.salary)



print("\nPolymorphism: Shape area() Circle Rectangle")

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

print(Circle(5).area())
print(Rectangle(4,6).area())



print("\nMethod overloading using default arguments")

class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(5))
print(calc.add(5,3))
print(calc.add(5,3,2))



print("\nOperator overloading (__add__)")

class Point:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        return Point(self.x + other.x)

p1 = Point(10)
p2 = Point(20)
p3 = p1 + p2
print(p3.x)



print("\nCreate Engine class and use it inside Car class")

class Engine:
    def start(self):
        return "Engine Started"

class Car2:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        return self.engine.start()

print(Car2().start_car())



print("\nCreate Team class that contains multiple Player objects")

class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self, players):
        self.players = players

    def show_players(self):
        return [p.name for p in self.players]

team = Team([Player("A"), Player("B"), Player("C")])
print(team.show_players())
