class Company:
    def company_name(self, name):
        print(name)

class Department(Company):
    def department_name(self):
        print("department_name: IT")

class Employee(Department):
    def employee_name(self):
        print("employee_name: Falgun")


e=Employee()
c_name = input("Enter company details")
e.company_name(c_name)
e.department_name()
e.employee_name()


