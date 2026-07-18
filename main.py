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

def view_students():
    if not students:
        #checks if the dictionary is empty
        print("\nNo Student Records Found!")
        return
    
    print("\n" + "=" * 33)
    print("         Student Records")
    print("=" * 33)

    for student_id, details in students.items():
        print(f"Student ID: {student_id}")
        print(f"Name      : {details["Name"]}")
        print(f"Age       : {details["Age"]}")
        print(f"Stream    : {details["Stream"]}")
        print(f"Branch    : {details["Branch"]}")
        print(f"Year      : {details["Year"]}")
        print(f"Sem       : {details["Sem"]}")
        print("-" * 33)

add_student()
add_student()

view_students()
