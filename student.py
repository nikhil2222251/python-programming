class Student:
    def __init__(self):
        self.name="Nikhil"
        self.age=24
        self.usn=420
    def study(self):
        print("Nikhil is not studying")

s1=Student()

print(s1.name)
print(s1.age)
print(s1.usn)

s1.study()