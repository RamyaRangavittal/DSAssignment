class person:
    def __init__(self,name):
        self.name= name

class Employee(person):
    def __init__(self,name,employee_id):
        person.__init__(self,name)
        self.employee_id=employee_id

class Manager(Employee):
    def __init__(self,name,employee_id,team_size):
        Employee.__init__(self,name,employee_id)
        self.team_size=team_size

    def show_details(self):
        print("Manager Details :" )
        print("Name :",self.name)
        print("Employee ID :", self.employee_id)
        print("Team size :", self.team_size)

#main program
if __name__=="__main__":
    manager= Manager("Suresh","E102",10)
    manager.show_details()

