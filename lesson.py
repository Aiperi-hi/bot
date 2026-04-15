'''
class Lesson:
    def __init__(self, name, age, heigh):
        self.name = name
        self.age = age
        self.heigh = heigh
    def info(self):
        return f'{self.name} info'

    def height(self):
        return f'Рост {self.name} состовляет {self.heigh}'

a = Lesson('bakbergen', 18, 1.75)
print(a.height())
'''
class Rezume:
    def __init__(self,age,work_expierence,expected_salary):
        self.age = age
        self.work_experience = work_expierence
        self.expected_salary = expected_salary

    def info (self):
        return f"Мне {self.age}лет, мой стаж работы в годах {self.work_experience}, я ожидаю зарплату {self.expected_salary}"

a = Rezume(18,1,50000)
print(a.info())