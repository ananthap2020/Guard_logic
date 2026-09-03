class Employee:
    def __init__(self, name, salary, role):
        self.name = name
        self.salary = salary
        self.role = role

    def info(self):
        return f"Name: {self.name}, Role: {self.role}, Salary: {self.salary}"

    def project(self, project_type="basic"):
        return f"{self.name} is assigned to a {project_type} project"

class Developer(Employee):
    def __init__(self, name, salary, role):
        super().__init__(name, salary, role)

    def project(self, project_type="DEEP FAKE DETECTION USING CONV2D"):
        return f"{self.name} is working on a {project_type} project"

    def work_hours(self, hours=9):
        return f"{self.name} works {hours} hours/day"

class Tester(Employee):
    def project(self, project_type="Testing"):
        return f"{self.name} is working on a {project_type} project"

    def work_hours(self, hours=9):
        return f"{self.name} works {hours} hours/day"

# Developer
d = Developer("Anantha", 150000, "Developer")
print(d.info())
print(d.project())
print(d.work_hours())

# Tester
t = Tester("Adarsh", 100000, "Tester")
print(t.info())
print(t.project())
print(t.work_hours())
