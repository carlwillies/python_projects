class Company:
    def __init__(self, name,location):
        self.name = name
        self.location = location
    
class Employee:
    def __init__(self, name, position, company):
        self.name = name
        self.position = position
        self.company = company
def display_info(entity):
    if isinstance(entity, Company):
        print(f"Company Name: {entity.name}, Location: {entity.location}")
    elif isinstance(entity, Employee):
        print(f"Employee Name: {entity.name}, Position: {entity.position}, Company: {entity.company.name}")
    else:
        print("Unknown entity type")
def display(duck):
    duck.display() 
comp=Company("TechCorp","New York")
emp=Employee("Alice","Developer",comp)
display_info(comp)
display_info(emp)
##display(emp)           
    