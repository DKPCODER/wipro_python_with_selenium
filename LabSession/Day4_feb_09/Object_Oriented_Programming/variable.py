# Class Variable, Instance Variable, and Local Variable in one file example

class Student:

    # Class Variable → common for all objects
    school = "St Joseph Convent"

    def __init__(self, name, marks):
        # Instance Variables → different for each object
        self.name = name
        self.marks = marks

    def show(self):
        # Local Variable → used only inside this method
        schoolcity = "Bangalore"

        print("Name:", self.name)
        print("Marks:", self.marks)
        print("City:", schoolcity)
        print("School:", self.school)


s1 = Student("Deepak", 90)
s2 = Student("Rahul", 85)

s1.show()
print()
s2.show()


# ---------------- EXPLANATION ----------------

# 1️⃣ Class Variable
# Declared inside class but outside methods
# Shared by all objects
# Example → school
# If changed → affects all objects

# 2️⃣ Instance Variable
# Declared using self inside constructor or methods
# Belongs to object individually
# Example → name, marks
# Each object can store different values

# 3️⃣ Local Variable
# Declared inside method
# Works only inside that method
# Example → schoolcity
# Cannot be accessed outside show() method
