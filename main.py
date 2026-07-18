import json

students = {}
#creates an empty dictionary to store all student records

def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

"""
- "open()" is a built-in Python function used to open a file for reading, writing, or appending.
- "students.json" is the filename. When opened in "w" (write) mode, Python creates it if it doesn't exist. If it already exists, its previous contents are overwritten.
- using "with" feature python automatically closes the file when you're done - even if an error occurs, hence safer and cleaner.
- "as file" creates a variable named file that refers to the opened file object.
- "json.dump" converts the Python dictionary into JSON-formatted text and writes that text into the "file" which represents the opened file "students.json"
- JSON always stores object keys as strings
- json.dump(object to save(source object), file to write into(destination file), spacing)
"""

def load_data():
    global students

    try:
        with open("students.json", "r") as file:
            students = json.load(file)

        students = {int(k): v for k, v in students.items()}

    except FileNotFoundError:
        students = {}

"""
- "load_data" function reads the contents of students.json, converts the JSON data into a Python dictionary, and stores it in the global students variable.
- "students = {}" is called a global variable because it exists outside all functions.
- "global students" is called because the dictionary exist outside of all the functions, because otherwise it would have been treated a different variable if within the load_data function.
- global students tells Python that we want to use and modify the existing students variable instead of creating a new local variable inside load_data().
- "try" means Try executing this block. If a matching exception occurs, jump to the corresponding except block instead of terminating the program.
- "open()" is a built-in Python function used to open a file for reading, writing, or appending.
- using "with" feature python automatically closes the file when you're done - even if an error occurs, hence safer and cleaner.
- "students.json" is the filename, open in "r"(read) mode.
- "students = json.load(file)" converts JSON-formatted text into the corresponding Python data types except key because JSON object keys are always strings, which is again a problem as student_id is needed in integer format.
- "students = {int(k): v for k, v in students.items()}" is called a dictionary comprehension.
- "students.items()" produces key-value pairs.
- "for k, v in students.items()" loops and during each iteration, k receives one key and v receives the corresponding value.
- "int(k)" converts every key from string to integer, it creates a new dictionary with integer keys and then assigns that new dictionary back to students.
- "except FileNotFoundError:" only runs if Python cannot find "students.json", so Python jumps directly to "students = {}"
"""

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

    save_data()

    print("\nStudent added successfully!")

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

        save_data()
        print("\nUpdated Student Details: ")
        display_student(student_id, students[student_id])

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
            save_data()
            print("\nRecord Deleted Successfully")
            break
        elif confirm == "N":
            print("\nDeletion Cancelled")
            break
        else:
            print("Please Enter only 'Y' or 'N'.")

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

load_data()
menu()
