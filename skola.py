class person:
    def __init__(self, id, name, surname, age, gender):
        self.id = id
        self.name = name 
        self.surname = surname
        self.age = age
        self.gender = gender

class student(person):
    def __init__(self, id, name, surname, age, gender, school):
        super().__init__(id, name, surname, age, gender)
        self.school = school

class employee(person):
    def __init__(self, id, name, surname, age, gender, job):
        super().__init__(id, name, surname, age, gender)
        self.job = job

jan = student(15)