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
        print("\nStudent ID already exists!")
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
Sample Update Function:
Enter Student ID to update: 101

Student Found!

Student ID : 101
Name       : Alice
Age        : 20
Department : CSE
Semester   : 3

What would you like to update?

1. Name
2. Age
3. Department
4. Semester
5. Cancel

Enter choice: 2

Enter new age: 21

Student updated successfully!
"""

def update_record():
    student_id = int(input("\nEnter Student ID to Update: "))

    if student_id not in students:
        print("\nStudent not found!")
        print("\nBack to Main Menu")
        return
    
    print("\nStudent Found!")
    display_student(student_id, students[student_id])

    while True:
        print("\nWhat would you like to Update?")
        print("1. Name")
        print("2. Age")
        print("3. Stream")
        print("4. Branch")
        print("5. Year")
        print("6. Sem")
        print("7. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            students[student_id]["Name"] = input("Enter New Name: ")
            print("Name updated successfully")

        elif choice == "2":
            students[student_id]["Age"] = int(input("Enter New Age: "))
            print("Age updated successfully")
    
        elif choice == "3":
            students[student_id]["Stream"] = input("Enter New Stream: ")
            print("Stream updated successfully")
    
        elif choice == "4":
            students[student_id]["Branch"] = input("Enter New Branch: ")
            print("Branch updated successfully")
    
        elif choice == "5":
            students[student_id]["Year"] = int(input("Enter New Year: "))
            print("Year updated successfully")
    
        elif choice == "6":
            students[student_id]["Sem"] = int(input("Enter New Sem: "))
            print("Sem updated successfully")

        elif choice == "7":
            print("\nUpdate Cancelled")
            print("Back to Main Menu")
            return
    
        else:
            print("\nInvalid choice! Please Try Again!")

        print("\nUpdated Student Details: ")
        display_student(student_id, students[student_id])

"""
Delete Sample:
Enter Student ID to delete: 101

Student Found!

Student ID : 101
Name       : Alice
Age        : 20
Department : CSE
Semester   : 3

Are you sure you want to delete this student? (y/n): y

Student deleted successfully!
"""

def delete_record():
    student_id = int(input("\nEnter Student ID to Delete: "))

    if student_id not in students:
        print("\nStudent Not Found!")
        return
    
    print("\nStudent Found!")
    display_student(student_id, students[student_id])

    while True:
        confirm = input("\nAre you sure you want to DELETE this record? (Y/N): ").upper()

        if confirm == "Y":
            del students[student_id]
            print("\nRecord Deleted Successfully")
            break
        elif confirm == "N":
            print("\nDeletion Cancelled")
            break
        else:
            print("Please Enter only 'Y' or 'N'.")

"""
Sample Menu:
========== Student Record Management ==========

1. Add Student
2. View Students
3. Exit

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
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()
        
        elif choice == "4":
            update_record()

        elif choice == "5":
            delete_record()
        
        elif choice == "6":
            print("\nThank You for using Student Record Management System!")
            break
        
        else:
            print("\nInvalid choice! Please Try Again!")

menu()
