import json
from abc import ABC, abstractmethod
from pathlib import Path

database = "manage_data.json"
data = {"students" : [],"teachers" : []}

if Path(database).exists():
    with open(database,"r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database,"w") as f:
        json.dump(data,f,indent = 4)

class Persons:
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass
    @abstractmethod
    def show_details(self):
        pass
    @staticmethod
    def Validate_email(email):
        if "@" in email and "." in email:
            return True
        else:
            return False

class Student(Persons):
    def get_roles(self):
        return "Student"

    def register(self):
        name = input("tell your name:- ")
        roll_no = int(input("tell your Roll number:- "))
        Class = input("tell your class:- ")
        section = input("tell your section :- ")
        age = int(input("tell your age:- "))
        email = input("tell your Email:- ")

        if not Persons.Validate_email(email):
            print("Invali Email")
            return

        for i in data['students']:
            if i['roll_no'] == roll_no and i['students'] == section:
                print("Student already exist")
                return

        data['students'].append({
            "name" : name,
            "roll_no" : roll_no,
            "age" : age,
            "Class" : Class,
            "section" : section,
            "email" : email,
            "grades" : {} 


        })
        save()
        print(f"Student {name} Registered")

    def show_details(self):
        roll_no = int(input("Tell your Roll Number:- "))
        Class = input("tell your class:- ")
        section = input("tell your section:- ")
        for s in data['students']:
            if s['roll_no'] == roll_no and s['Class'] == Class and s['section'] == section:
                grades = s['grades']
                avg = sum(grades.values())/len(grades) if grades else 0
                print(f"\n Name : {s['name']}")
                print(f"Class : {s['Class']}")
                print(f"Section : {s['section']}")
                print(f"Roll no : {s['roll_no']}")
                print(f"Age : {s['age']}")
                print(f"Email : {s['email']}")
                print(f"Grade : {grades}")
                print(f"Average : {avg:.1f}")
                

                return
            
    
        


    def add_grade(self):
        roll_no = int(input("tell your Roll number:- "))
        Class = input("tell your Class:- ")
        subject = input("Subject:- ")
        marks = float(input("Marks:- "))
        section = input("tell your section:- ")

        for i in data['students']:
            if i['roll_no'] == roll_no and i['section'] == section and i['Class'] == Class:
                i['grades'][subject] = marks
                save()
                print("Grade added successfully")
                return
        print("Student not Found")


        

class Teacher(Persons):
    def get_roles(self):
        return "Teacher"

    def register(self):
        name = input("tell your name:- ")
        subject = input("Subject:- ")
        age = int(input("tell your age:- "))
        email = input("tell your email:- ")
        emp_id = input("tell your Employee Id:- ")

        if not Persons.Validate_email(email):
            print("Invalid Email")
            return

        for i in data['teachers']:
            if i['emp_id'] == emp_id:
                print("Teacher already exist")
                return


        data['teachers'].append({
            "name" : name,
            "subject" : subject,
            "age" : age,
            "email" : email,
            "emp_id" : emp_id
        })
        save()
        print(f"Teacher {name} Register")

    def show_details(self):
        emp_id = input("Tell your Employee Id:- ")
        for t in data['teachers']:
            if t['emp_id'] == emp_id:
                print(f"\n Name : {t['name']}")
                print(f"Age : {t['age']}")
                print(f"Subject : {t['subject']}")
                print(f"Email Id : {t['email']}")
                print(f"Employee Id : {t['emp_id']}")
                return
            print("Teacher are not Found")

print("Press 1 for Register a Student")
print("Press 2 for Register a Teacher")
print("Press 3 for Add Grades")
print("Press 4 for Show Student Details")
print("Press 5 for Show Teacher Details")

choice = int(input("Please tell your Choice:- "))

stud = Student()
tech = Teacher()

if choice == 1:
    stud.register()
elif choice == 2:
    tech.register()
elif choice == 3:
    stud.add_grade()
elif choice == 4:
    stud.show_details()
elif choice == 5:
    tech.show_details()


        




