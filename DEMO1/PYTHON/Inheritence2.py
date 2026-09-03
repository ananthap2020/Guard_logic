# #Single
class Employee:
    def login(self):
        print("Employee logged in")

class Developer(Employee):
    def write_code(self):
        print("Writing Python code")

d = Developer()
d.login()
d.write_code()


# #Multilevel
class GrandFather:
    def land(self):
        print("Grandfather owns land")

class Father(GrandFather):
    def house(self):
        print("Father owns a house")

class Son(Father):
    def bike(self):
        print("Son owns a bike")

s = Son()
s.land()
s.house()
s.bike()


# #Multiple
class FrontendDeveloper:
    def frontend(self):
        print("Develops React Application")

class BackendDeveloper:
    def backend(self):
        print("Develops Django APIs")

class FullStackDeveloper(FrontendDeveloper, BackendDeveloper):
    def deploy(self):
        print("Deploys Application")

fs = FullStackDeveloper()
fs.frontend()
fs.backend()
fs.deploy()


# #Hierarchical
class Employee:
    def login(self):
        print("Employee Login")

class Developer(Employee):
    def code(self):
        print("Writing Code")

class Tester(Employee):
    def test(self):
        print("Testing Software")

class HR(Employee):
    def recruit(self):
        print("Recruiting Employees")

d = Developer()
t = Tester()
h = HR()

d.login()
d.code()

t.login()
t.test()

h.login()
h.recruit()


# #Hybrid
class Employee:
    def login(self):
        print("Employee Login")

class Developer(Employee):
    def code(self):
        print("Writing code")

class CloudEngineer:
    def deploy(self):
        print("Deploying to AWS")

class DevOpsEngineer(Developer, CloudEngineer):
    def monitor(self):
        print("Monitoring Servers")

devops = DevOpsEngineer()
devops.login()
devops.code()
devops.deploy()
devops.monitor()
