#parent class 1
class Employee:
    def __init__(self,name):
        self.name=name

    def show_employee(self):
        print("Employee name:",self.name)

#parent class 2
class Automationskills:
    def write_script(self):
        print("Writing selenium scripts")

#Child class
class AutomationTester(Employee,Automationskills):
    def execute_tests(self):
        print("Executing Automation Tests")

#main section
if __name__== "__main__":
    
    tester= AutomationTester("Tom")
    tester.show_employee()
    tester.write_script()
    tester.execute_tests()
        