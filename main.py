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

add_student()
add_student()
print("\n", students)
