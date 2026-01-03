class Py_employee():
    language = "PYTHON"  #This is a class attribute
    salary = 300000

    def getinfo(self):
        print(f"the language is {self.language} and his salary is {self.salary}")

    def greet (self):
        print(f"Good Morning")
Raza = Py_employee()
Raza.name = "Mohd Sibtain Raza Khan"   #This is a object/instance attribute
Raza.language = "Javascript"
# print(Raza.name,Raza.language,Raza.salary)
Raza.greet()
Raza.getinfo()
# here name is instance attribute while salary and language is class attribute