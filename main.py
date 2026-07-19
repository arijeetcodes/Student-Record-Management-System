import json

students = {}
#creates an empty dictionary to store all student records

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

def add_student(): 
    #creating add_student() function
    student_id = int(input("\nEnter Student ID: "))

    if student_id in students: 
        #checking whether the entered ID already exists in the dictionary
        print("\nStudent ID already exists!")
        return
    
    #creating variables to take the values for our dictionary
    while True:
        name = input("Enter Name: ").strip()

        if name:
            break

        print("Name cannot be empty.")

    while True:
        try:
            age = int(input("Enter Age: "))
            if 1 <= age <= 120:
                break
            print("Age must be between 1 and 120!")
        except ValueError:
            print("Please Enter a Valid Age!")

    while True:
        stream = input("Enter Stream: ").strip()

        if stream:
            break

        print("Stream cannot be empty.")

    while True:
        branch = input("Enter Branch: ").strip()

        if branch:
            break

        print("Branch cannot be empty.")

    while True:
        try:
            year = int(input("Enter Year: "))
            if 1 <= year <= 6:
                break
            print("Year must be between 1 and 6!")
        except ValueError:
            print("Please Enter a Valid Year!")

    while True:
        try:
            sem = int(input("Enter Sem: "))
            if 1 <= sem <= 12:
                break
            print("Sem must be between 1 and 12!")
        except ValueError:
            print("Please Enter a Valid Sem!")

    while True:
        try:
            fees = float(input("Enter Sem Fees: "))
            if 0 <= fees <= 1000000:
                break
            print("Year must be between 0 and 1000000!")
        except ValueError:
            print("Please Enter a Sem Fees!")

    students[student_id] = {
        #assigning obtained values to our dictionary
        "Name": name,
        "Age": age,
        "Stream": stream,
        "Branch": branch,
        "Year": year,
        "Sem": sem,
        "Sem Fees": fees,
        "Subjects": {}
    }

    save_data()

    print("\nStudent added successfully!")

def add_marks():
    student_id = int(input("\nEnter Student ID: "))

    if student_id not in students:
        print("\nStudent Not Found!")
        return
    
    print("\nStudent Found!")
    display_student(student_id, students[student_id])

    while True:
        subject = input("\nEnter Subject Name (or type 'Submit' to finish): ").strip().upper()

        if subject == "SUBMIT":
            break

        if subject in students[student_id]["Subjects"]:
            print(f"\n{subject} already exists!")
            print("Use Update Record to Modify It!")
            continue

        while True:
            try:
                point = int(input(f"Enter Grade Point for {subject}: "))

                if 0 <= point <= 10:
                    break

                print("Grade Point must be between 0 and 10.")

            except ValueError:
                print("Please Enter a Valid Grade Point!")
        
        while True:
            try:
                credit = float(input(f"Enter Credit for {subject}: "))

                if 1 <= credit <= 5:
                    break

                print("Credit must be between 1 and 5.")

            except ValueError:
                print("Please Enter a Valid Credit.")

        credit_points = point*credit

        students[student_id]["Subjects"][subject] = {
            "Grade Point": point,
            "Credit": credit,
            "Credit Points": credit_points
        }
    
    save_data()

    print("\nCredit Points Added Successfully!")

def display_student(student_id, details):
    print(f"\nStudent ID: {student_id}")
    print(f"Name      : {details['Name']}")
    print(f"Age       : {details['Age']}")
    print(f"Stream    : {details['Stream']}")
    print(f"Branch    : {details['Branch']}")
    print(f"Year      : {details['Year']}")
    print(f"Sem       : {details['Sem']}")
    print(f"Sem Fees  : {details['Sem Fees']}")
    print("Subjects: ")

    if details["Subjects"]:
        for subject, info in details["Subjects"].items():
            print(
                    f"  {subject}: "
                    f"Grade Point = {info['Grade Point']}, "
                    f"Credit = {info['Credit']}, "
                    f"Credit Points = {info['Credit Points']}"
                  )

    else:
        print("  No Subjects Added Yet!")

    print("-" * 33)
#we are creating a new function (helper function) to avoid code reuse

"""
- details is simply the dictionary for one student at a time.
- if details["Marks"] is non-empty(True) then execute, else return False.
- .items() returns both the key and the value of every item in the temporary dictionary for each iteration of the loop and then print it in the {subject}: {credit_points} format
"""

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
            new_point = int(input("Enter New Grade Point: "))
            details["Subjects"][subject]["Grade Point"] = new_point
            credit = details["Subjects"][subject]["Credit"]
            details["Subjects"][subject]["Credit Points"] = new_point * credit
            print("\nGrade Point updated successfully!")

        elif choice == "3":
            new_credit = float(input("Enter New Credit: "))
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
        print("7. Sem Fees")
        print("8. Marks")
        print("9. Exit")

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
            students[student_id]["Sem Fees"] = float(input("Enter New Sem Fees: "))
            print("Sem Fees updated successfully")

        elif choice == "8":
            update_marks(student_id, students[student_id])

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
    student_id = int(input("\nEnter Student ID to Delete: "))

    if student_id not in students:
        print("\nStudent Not Found!")
        return
    
    print("\nStudent Found!")
    display_student(student_id, students[student_id])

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
