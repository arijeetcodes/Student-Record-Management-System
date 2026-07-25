import json

students = {}

def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def load_data():
    global students

    try:
        print("\nLoading Records...")

        with open("students.json", "r") as file:
            students = json.load(file)

        students = {int(k): v for k, v in students.items()}

        print(f"\n{len(students)} student record(s) loaded successfully")

    except FileNotFoundError:
        students = {}
        print("\nNo existing records found! Starting with an empty database!")

def get_int(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(prompt))

            if min_value <= value <= max_value:
                return value
            
            print(f"Enter a value between {min_value} and {max_value}.")

        except ValueError:
            print(f"Please Enter a Valid Input")

def get_float(prompt, min_value, max_value):
    while True:
        try:
            value = float(input(prompt))

            if min_value <= value <= max_value:
                return value
            
            print(f"Enter a value between {min_value} and {max_value}.")

        except ValueError:
            print(f"Please Enter a Valid Input")

def get_str(prompt, error_message="Input cannot be empty."):
    while True:
            value = input(prompt).strip()

            if value:
                return value
            
            print(error_message)

def search_student():
    student_id = get_int("\nEnter Student ID: ", 1, 1000000000000000)

    if student_id not in students:
        print("\nStudent not found!")
        return None
    
    print("\nStudent Found!\n")
    print("-" * 33)
    display_student(student_id, students[student_id])

    return student_id

def add_student(): 
    student_id = get_int("\nEnter Student ID: ", 1, 1000000000000000)

    if student_id in students: 
        print("\nStudent ID already exists!")
        return

    name = get_str("Enter Name: ", "Name cannot be Empty!")
    age = get_int("Enter Age: ", 1, 120)
    stream = get_str("Enter Stream: ", "Stream cannot be Empty!")
    branch = get_str("Enter Branch: ", "Branch cannot be Empty!")
    year = get_int("Enter Year: ", 1, 5)
    sem = get_int("Enter Semester: ", 1, 10)
    sec = get_str("Enter Section: ", "Section cannot be Empty!")
    clss = (f"{stream} {branch} {year}{sec}")
    fees = get_float("Enter Semester Fees: ", 0, 1000000)

    students[student_id] = {
        "Name": name,
        "Age": age,
        "Stream": stream,
        "Branch": branch,
        "Year": year,
        "Semester": sem,
        "Section": sec,
        "Class": clss,
        "Semester Fees": fees,
    }

    save_data()

    print("\nStudent added successfully!")


def display_student(student_id, details):
    print(f"\nStudent ID   : {student_id}")
    print(f"Name         : {details['Name']}")
    print(f"Age          : {details['Age']}")
    print(f"Stream       : {details['Stream']}")
    print(f"Branch       : {details['Branch']}")
    print(f"Year         : {details['Year']}")
    print(f"Semester     : {details['Semester']}")
    print(f"Section      : {details['Section']}")
    print(f"Class        : {details['Class']}")
    print(f"Semester Fees: {details['Semester Fees']}")
    print("-" * 33)

def view_students():
    if not students:
        print("\nNo Student Records Found!")
        return
    
    print("\n" + "=" * 33)
    print("         Student Records")
    print("=" * 33)

    for student_id, details in students.items():
        display_student(student_id, details)

def update_class(student_id):
    students[student_id]["Class"] = (
        f"{students[student_id]['Stream']} "
        f"{students[student_id]['Branch']} "
        f"{students[student_id]['Year']}"
        f"{students[student_id]['Section']}"
    )

def update_record():
    student_id = search_student()

    if student_id is None:
        return

    while True:
        print("\nWhat would you like to Update?")
        print("1. Name")
        print("2. Age")
        print("3. Stream")
        print("4. Branch")
        print("5. Year")
        print("6. Semester")
        print("7. Section")
        print("8. Semester Fees")
        print("9. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            students[student_id]["Name"] = get_str("Enter New Name: ", "Name cannot be Empty!")
            print("Name updated successfully")

        elif choice == "2":
            students[student_id]["Age"] = get_int("Enter New Age: ", 1, 120)
            print("Age updated successfully")
    
        elif choice == "3":
            students[student_id]["Stream"] = get_str("Enter New Stream: ", "Stream cannot be Empty!")
            update_class(student_id)
            print("Stream updated successfully")
    
        elif choice == "4":
            students[student_id]["Branch"] = get_str("Enter New Branch: ", "Branch cannot be Empty!")
            update_class(student_id)
            print("Branch updated successfully")
    
        elif choice == "5":
            students[student_id]["Year"] = get_int("Enter New Year: ", 1, 5)
            update_class(student_id)
            print("Year updated successfully")
    
        elif choice == "6":
            students[student_id]["Semester"] = get_int("Enter New Semester: ", 1, 10)
            print("Semester updated successfully")

        elif choice == "7":
            students[student_id]["Section"] = get_str("Enter New Section: ", "Section cannot be Empty!")
            update_class(student_id)
            print("Section updated successfully")

        elif choice == "8":
            students[student_id]["Semester Fees"] = get_float("Enter New Semester Fees: ", 1, 1000000)
            print("Semester Fees updated successfully")

        elif choice == "9":
            print("\nUpdate Cancelled")
            print("Back to Main Menu")
            return
    
        else:
            print("\nInvalid choice! Please Try Again!")

        save_data()
        print("\nUpdated Student Details: ")
        display_student(student_id, students[student_id])

def delete_record():
    student_id = search_student()

    if student_id is None:
        return

    while True:
        confirm = input("\nAre you sure you want to DELETE this record? (Y/N): ").strip().upper()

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
        print("2. View All Students")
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
            print("\nThank You for using Student Record Management System!\n")
            break
        
        else:
            print("\nInvalid choice! Please Try Again!")

load_data()
menu()
