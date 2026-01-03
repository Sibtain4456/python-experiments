class Py_employee():
    language = "PYTHON"  #This is a class attribute
    salary = 300000

class C_employee():
    language = "C lang"   #This is a class attribute
    salary = 150000

Raza = Py_employee()
Raza.name = "Mohd Sibtain Raza Khan"   #This is a object/instance attribute
Raza.language = "Javascript"
print(Raza.name,Raza.language,Raza.salary)

zaid = C_employee()
zaid.name = "Mohd Zaid Farooqui"   #This is a object attribute
print(zaid.name,zaid.language,zaid.salary)

# here name is instance attribute while salary and language is class attribute