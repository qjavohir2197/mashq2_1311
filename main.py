class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.__salary = salary

    def get_salary(self, requester):
        if isinstance(requester, Manager):
            return self.__salary
        else:
            return "maxfiy"

    def set_salary(self, requester, new_salary):
        if isinstance(requester, HR):
            self.__salary = new_salary
            print(f"{self.name} uchun ish haqi o‘zgartirildi: {new_salary}")
        else:
            print("Faqat HR ish haqi o‘zgartira oladi!")


class HR(Employee):
    pass


class Manager(Employee):
    pass
  
emp = Employee("Ali", "Dasturchi", 5000)
hr = HR("Madina", "HR", 7000)
manager = Manager("Aziz", "Manager", 8000)

print(emp.get_salary(manager)) 
print(emp.get_salary(hr))       

emp.set_salary(manager, 6000)  
emp.set_salary(hr, 6000)    
