class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def annual_salary(self):
        return self.__salary * 12

    def bonus(self):
        if self.__salary >= 50000:
            return self.__salary * 10 / 100
        else:
            return self.__salary * 5 / 100


E = Employee("Rafeya", 60000)

print("Annual Salary:", E.annual_salary())
print("Bonus:", E.bonus())