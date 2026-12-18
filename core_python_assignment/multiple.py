class Admin:
    def admin_method(self):
        print("admin_method")

class Employee():
    def emp_method(self):
        print("emp_method")

class Manager():
    def manager_method(self):
        print("manager_method")

class HR(Admin, Employee, Manager):
    def hr_method(self):
        print("hr_method")


h = HR()
h.admin_method()
h.emp_method()
h.manager_method()
h.hr_method()