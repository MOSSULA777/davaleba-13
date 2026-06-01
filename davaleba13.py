
# TASK 1


class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says: Woof!")

    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")



print("=" * 40)
print("TASK 1: Dog Class")
print("=" * 40)

dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

dog1.bark()
dog1.info()
dog2.bark()
dog2.info()



# TASK 2


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height



print("\n" + "=" * 40)
print("TASK 2: Rectangle Class")
print("=" * 40)

r1 = Rectangle(5, 3)
r2 = Rectangle(4, 4)

print(f"Rectangle 1 — Width: {r1.width}, Height: {r1.height}")
print(f"  Area:      {r1.area()}")
print(f"  Perimeter: {r1.perimeter()}")
print(f"  Is square: {r1.is_square()}")

print(f"\nRectangle 2 — Width: {r2.width}, Height: {r2.height}")
print(f"  Area:      {r2.area()}")
print(f"  Perimeter: {r2.perimeter()}")
print(f"  Is square: {r2.is_square()}")



# TASK 3


class BankAccount:
    bank_name = "Step Bank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"✅ Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"✅ Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")

    def show_balance(self):
        print(f"🏦 {self.bank_name} | Owner: {self.owner} | Balance: ${self.balance:.2f}")



print("\n" + "=" * 40)
print("TASK 3: Bank Account")
print("=" * 40)

acc1 = BankAccount("Alice", 500)
acc2 = BankAccount("Bob")

acc1.show_balance()
acc1.deposit(200)
acc1.withdraw(100)
acc1.withdraw(700)
acc1.show_balance()

print()
acc2.show_balance()
acc2.deposit(50)
acc2.show_balance()



# TASK 4


class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(f"✅ Added: {student.name} (Grade: {student.grade})")

    def average(self):
        if not self.students:
            return 0.0
        total = sum(s.grade for s in self.students)
        return round(total / len(self.students), 2)

    def top_student(self):
        if not self.students:
            return None
        best = max(self.students, key=lambda s: s.grade)
        return best.name



print("\n" + "=" * 40)
print("TASK 4: Student & Classroom")
print("=" * 40)

classroom = Classroom()
classroom.add_student(Student("Alice", 9))
classroom.add_student(Student("Bob", 7))
classroom.add_student(Student("Carol", 10))
classroom.add_student(Student("David", 8))
classroom.add_student(Student("Eve", 6))

print(f"\nClass average:  {classroom.average()}")
print(f"Top student:    {classroom.top_student()}")