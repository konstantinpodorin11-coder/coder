#Вариант 21

class Student:
    def __init__(self, name, points):
        self.name = name
        self.points = points

    def add_points(self, amount):
        self.points += amount
        return self.points

a = Student("Анна", 25)
b = Student("Иван", 22)

print(a.name, a.points)
print(b.name, b.points)
print(a.add_points(1))
print(a.points, b.points)
