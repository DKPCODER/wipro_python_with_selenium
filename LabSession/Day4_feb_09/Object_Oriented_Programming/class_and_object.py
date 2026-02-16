class Employee:
    def set_data(self, emp_id, emp_name, emp_dept):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_dept = emp_dept
    def display(self):
        print(self.emp_id, self.emp_name, self.emp_dept)
e1 = Employee()
e2 = Employee()
e1.set_data(101, "Rahul", "IT")
e2.set_data(102, "Anita", "HR")
e1.display()
e2.display()

# Create a class Rectangle with a constructor that takes length and width and stores area and perimeter as object attributes.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        self.area = length * width
        self.perimeter = 2 * (length + width)

    def display(self):
        print(self.length, self.width, self.area, self.perimeter)


r = Rectangle(10, 5)
r.display()

# Create a class Book with attributes title and author.Create 3 different book objects and print all details.
class Book:
    def set_data(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print(self.title, self.author)


b1 = Book()
b2 = Book()
b3 = Book()

b1.set_data("Sunrises", "Ravi")
b2.set_data("Lotus", "Aman")
b3.set_data("Ganga", "Sita")

b1.display()
b2.display()
b3.display()
