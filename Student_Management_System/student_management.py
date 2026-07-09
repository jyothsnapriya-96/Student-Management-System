import json
students = []
def save_students():

    with open("students.txt", "w") as file:
        json.dump(students, file, indent=4)
def load_students():

    global students

    try:
        with open("students.txt", "r") as file:
            students = json.load(file)

    except:
        students = []
def add_student():

    while True:
        student_id = input("Enter Student ID: ")

        if student_id.strip() == "":
            print("Student ID cannot be empty!")
        else:
            break

    while True:
        name = input("Enter Student Name: ")

        if name.strip() == "":
            print("Name cannot be empty!")
        else:
            break
    while True:
        age = input("Enter Student Age: ")

        if age.isdigit():
            break
        else:
            print("Age should contain only numbers!")

    while True:
        course = input("Enter Course: ")

        if course.strip() == "":
            print("Course cannot be empty!")
        else:
            break

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    save_students()

    print("\nStudent Added Successfully!")
def view_students():

    if len(students) == 0:
        print("\nNo Students Found!")
        return

    print("\n========== Student List ==========")

    for student in students:
        print(f"ID     : {student['id']}")
        print(f"Name   : {student['name']}")
        print(f"Age    : {student['age']}")
        print(f"Course : {student['course']}")
        print("-----------------------------")
def search_student():
    search_id = input("Enter Student ID to Search: ").strip()
    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found!")
            print(f"ID     : {student['id']}")
            print(f"Name   : {student['name']}")
            print(f"Age    : {student['age']}")
            print(f"Course : {student['course']}")
            return
    print("\nStudent Not Found!")
def update_student():

    update_id = input("Enter Student ID to Update: ")

    for student in students:

        if student["id"] == update_id:

            print("\nStudent Found!")

            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")
            save_students()
            print("\nStudent Updated Successfully!")
            return

    print("\nStudent Not Found!")

def delete_student():

    delete_id = input("Enter Student ID to Delete: ")

    for student in students:

        if student["id"] == delete_id:

            confirm = input("Are you sure? (yes/no): ")

            if confirm.lower() == "yes":
                students.remove(student)
                save_students()
                print("\nStudent Deleted Successfully!")
            else:
                print("\nDeletion Cancelled")

            return

    print("\nStudent Not Found!")
load_students()

while True:
    print("\n" + "=" * 40)
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 40)

    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
