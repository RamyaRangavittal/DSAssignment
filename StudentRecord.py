class Student:
    def __init__(self,name,grade,department):
        self.name=name
        self.grade=grade
        self.department=department

    def print_info(self):
        print("Student name :", self.name)
        print("Grade :", self.grade)
        print("Department :", self.department)

    print("---------------------------------------------------")
    def upgrade_grade(self,new_grade):
        self.grade=new_grade
        print(f"updated grade {self.name}")

if __name__=="__main__":

    student1= Student("Ram","A","Electronics")
    student2= Student("Sam","B","CSE")
    student3= Student("Tom","C","EEE")
    students=[student1,student2,student3]
    print("______student Records_______")
    for s in students:
        s.print_info()
    print("------updating grade of student 2------")
    student2.upgrade_grade("A")
    student2.print_info()