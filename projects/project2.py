class Employee:
    company_name="TechCorp"
    employees_created=0
    def __init__(self, name,salary, position):
        self.name = name
        self.salary = salary
        self.position = position
        Employee.employees_created += 1

    def __str__(self):
        return f"{self.name} _ {self.position}."
    def give_raise(self,percentage ):
        self.salary += self.salary * (percentage/100)
        return self.salary
    def from_string(cls, emp_str):
        name, salary, position = emp_str.split(',')
        
        return cls(name, float(salary), position)
    @classmethod
    #alternative constructor with default role
    def create_developer(cls,name,salary):
        return cls(name,salary,"developer")
    @classmethod
    def get_total_employees(cls):
        return cls.employees_created
    #class method to modify company name
    @classmethod
    def set_company_name(cls, new_name):
        cls.company_name = new_name
        return f"Company name updated to {new_name}"
    #class method to get class statistics
    @classmethod
    def get_employee_summary(cls):
        summary = f"Company: {cls.company_name}\n"
        summary += f"Total Employees: {cls.employees_created}\n"
        return summary
    
if __name__ == "__main__":
    emp1=Employee("John Doe", 60000, "Manager")
    emp2=Employee.create_developer("Jane Smith", 80000)
    print(emp1)
    print(emp2)
    print(f"Total Employees: {Employee.get_total_employees()}")
    print(emp1.give_raise(10))
    print(Employee.set_company_name("InnovateTech"))
    print(Employee.get_employee_summary())
    print(f"")
    