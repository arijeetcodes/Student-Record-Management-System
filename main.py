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
    
    print("\nStudent Found!")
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
        "Subjects": {}
    }

    save_data()

    print("\nStudent added successfully!")

def get_letter_grade(point):
    grades = {
        10: "O",
        9: "A",
        8: "B",
        7: "C",
        6: "D",
        5: "Pass"
    }
    return grades.get(point, "Fail")

def add_marks():
    student_id = search_student()

    if student_id is None:
        return

    while True:
        subject = input("\nEnter Subject Name (or type 'Submit' to finish): ").strip().upper()

        if subject == "SUBMIT":
            break

        if subject in students[student_id]["Subjects"]:
            print(f"\n{subject} already exists!")
            print("Use Update Record to Modify It!")
            continue

        point = get_int(f"Enter Grade Point for {subject}: ", 0, 10)
        grade = get_letter_grade(point)
        credit = get_float(f"Enter Credit for {subject}: ", 0, 5)
        credit_points = point*credit

        students[student_id]["Subjects"][subject] = {
            "Letter Grade": grade,
            "Grade Point": point,
            "Credit": credit,
            "Credit Points": credit_points
        }
    
    save_data()

    print("\nCredit Points Added Successfully!")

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
    print("\nSubjects: ")
    print("-" * 60)
    print(f"{'Subject':15}{'Grade':>10}{'Point':>10}{'Credit':>10}{'Cr.Points':>15}")
    #they reserve 15, 10, 10, 15 spaces each for a column
    print("-" * 60)

    if details["Subjects"]:
        for subject, info in details["Subjects"].items():
            print(
                f"{subject:15}"
                f"{info['Letter Grade']:>10}"
                f"{info['Grade Point']:>10}"
                f"{info['Credit']:>10}"
                f"{info['Credit Points']:>15}"
            )

    else:
        print("  No Subjects Added Yet!")

    print("-" * 60)

def update_marks(student_id, details):
    if not details["Subjects"]:
        print("\nNo Subjects added yet!")
        return
    
    subject = input("\nEnter Subject Name to Update: ").strip().upper()

    if subject not in details["Subjects"]:
        print("\nSubject not found!")
        return
    
    while True:
        print("\nWhat would you like to Update?")
        print("1. Subject Name")
        print("2. Grade Point")
        print("3. Credit")
        print("4. Back to Update Menu")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            new_subject = input("Enter New Subject Name: ").strip().upper()
            details["Subjects"][new_subject] = details["Subjects"].pop(subject)
            subject = new_subject
            print("\nSubject updated successfully!")

        elif choice == "2":
            new_point = get_int("Enter New Grade Point: ", 0, 10)
            details["Subjects"][subject]["Grade Point"] = new_point
            details["Subjects"][subject]["Letter Grade"] = get_letter_grade(new_point)
            credit = details["Subjects"][subject]["Credit"]
            details["Subjects"][subject]["Credit Points"] = new_point * credit
            print("\nGrade Point updated successfully!")

        elif choice == "3":
            new_credit = get_float("Enter New Credit: ", 0, 5)
            details["Subjects"][subject]["Credit"] = new_credit
            point = details["Subjects"][subject]["Grade Point"]
            details["Subjects"][subject]["Credit Points"] = point * new_credit
            print("\nCredit updated successfully!")

        elif choice == "4":
            print("\nBack to Update Menu")
            break

        else:
            print("\nInvalid choice! Please Try Again!")

        save_data()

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
        print("9. Marks")
        print("10. Exit")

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
            update_marks(student_id, students[student_id])

        elif choice == "10":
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
        print("6. Add Marks")
        print("7. Exit")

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
            add_marks()
        
        elif choice == "7":
            print("\nThank You for using Student Record Management System!\n")
            break
        
        else:
            print("\nInvalid choice! Please Try Again!")

load_data()
menu()
