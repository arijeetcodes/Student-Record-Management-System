"""
Sample Data Structue:
students = {} - empty dictionary

students = {
    101: {}
} - nested dictionary

students = {
    101: {
        "name": "Alice",
        "age": 20,
        "department": "CSE",
        "semester": 3
    }
}
"""

students = {}
#creates an empty dictionary to store all student records

def add_student(): 
    #creating add_student() function
    student_id = int(input("\nEnter Student ID: "))

    if student_id in students: 
        #checking whether the entered ID already exists in the dictionary
        print("Student ID already exists!")
        return
    
    #creating variables to take the values for our dictionary
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    stream = input("Enter Stream: ")
    branch = input("Enter Branch: ")
    year = int(input("Enter Year: "))
    sem = int(input("Enter Sem: "))

    students[student_id] = {
        #assigning obtained values to our dictionary
        "Name": name,
        "Age": age,
        "Stream": stream,
        "Branch": branch,
        "Year": year,
        "Sem": sem
    }

    print("\nStudent added successfully!")

"""
Sample Record:
========== Student Records ==========

Student ID : 101
Name       : Alice
Age        : 20
Department : CSE
Semester   : 3

----------------------------

Student ID : 102
Name       : Bob
Age        : 19
Department : ECE
Semester   : 2

----------------------------
"""

def display_student(student_id, details):
    print(f"\nStudent ID: {student_id}")
    print(f"Name      : {details["Name"]}")
    print(f"Age       : {details["Age"]}")
    print(f"Stream    : {details["Stream"]}")
    print(f"Branch    : {details["Branch"]}")
    print(f"Year      : {details["Year"]}")
    print(f"Sem       : {details["Sem"]}")
    print("-" * 33)
#we are creating a new function (helper function) to avoid code reuse

def view_students():
    if not students:
        #checks if the dictionary is empty
        print("\nNo Student Records Found!")
        return
    
    print("\n" + "=" * 33)
    print("         Student Records")
    print("=" * 33)

    for student_id, details in students.items():
        display_student(student_id, details)

def search_student():
    student_id = int(input("\nEnter Student ID to search: "))

    if student_id in students:
        print("\nStudent Found!")
        display_student(student_id, students[student_id])
    else:
        print("\nStudent not found!")

"""
Sample Menu:
========== Student Record Management ==========

1. Add Student
2. View Students
3. Search Student
4. Exit

Enter your choice:
"""

def menu():
    while True:
        #creates an infinite loop until break
        print("\n" + "=" * 44)
        print("         Student Record Management")
        print("=" * 44)
        print("1. Add Student")
        print("2. View Student")
        print("3. Search Student")
        print("4. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()
        
        elif choice == "4":
            print("\nThank You for using Student Record Management System!")
            break
        
        else:
            print("\nInvalid choice! Please Try Again!")

menu()
