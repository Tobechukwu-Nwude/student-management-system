# this program is a command line python application designed to manage student records
# It allows users to perform basic operations such as adding viewing, searching, updating and deleting student
# information
# Features
# 1. add a student 2. view all students 3. search for a student (by ID) 5. Delete a student 6. Save and load
# data from a file



student1 = {"Registration number": 2507441,
           "Name": "Tobechukwu John",
           "Age": 17,
           "Course": "Computer Science",}
student2 = {"Registration number": 2503425,
           "Name": "John Doe",
           "Age": 18,
           "Course": "International relations",}
student3 = {"Registration number": 2508342,
           "Name": "Christopher henry",
           "Age": 15,
           "Course": "Mechanical Engineering",}
student4 = {"Registration number": 2504798,
           "Name": "Grace hercules",
           "Age": 18,
           "Course": "Civil Engineering",}
student5= {"Registration number": 2507483,
           "Name": "Nathan Iwe",
           "Age": 17,
           "Course": "Electrical engineering",}
student6 = {"Registration number": 2508493,
           "Name": "Jesse hello",
           "Age": 19,
           "Course": "Law",}
student7 = {"Registration number": 2507325,
           "Name": "Eno Bando",
           "Age": 17,
           "Course": "Law",}


students =[student1, student2, student3, student4, student5, student6, student7,]



def add_student():
    while True:
        try:
            registration_number = int(input("Registration number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    for student in students:
        if student["Registration number"] == registration_number:
            print("Registration number already exists!")
            return
    name = input("Name: ").capitalize()

    while True:
        try:
            age = int(input("Age: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")


    course = input("Course: ").capitalize()



    new_student = {"Registration number": registration_number,
                   "Name": name,
                   "Age": age,
                   "Course": course,}
    students.append(new_student)
    print("Student added successfully")
    view_student()
def view_student():
    for student in students:
        print(student)
def search_student():
    while True:
        try:
            reg = int(input("Registration number: "))
            break
        except ValueError:
            print("wrong input. Pleas type in a number")
    for student in students:
        if student["Registration number"] == reg:
            print("Student found")
            print(student)
            return

    print("Student Not Found")



def delete_student():
    while True:
        try:
            reg = int(input("Registration number: "))
            break
        except ValueError:
            print("wrong input. Pleas type in a number")


    for student in students:
        if student["Registration number"] == reg:
            print("Student found")
            students.remove(student)
            print("Student has been removed")
            view_student()
            return
    print("Student Not Found")



def update_student():
    while True:
        try:

            reg = int(input("Registration number: "))
            break
        except ValueError:
            print("wrong input. Pleas type in a number")

    for student in students:
        if student["Registration number"] == reg:
            print("Student found")

            while True:
                try:
                    name = input("what is this students updated name?: ")
                    break
                except ValueError:
                    print("Type in a valid input")

            while True:
                try:
                    age = int(input("what is this students updated age?: "))
                    break
                except ValueError:
                    print("Type in a valid input")

            course = input("what is this students updated course?: ")


            student["Name"]=name
            student["Age"] = age
            student["Course"] = course
            view_student()
            return
    print("Student Not found")
def main():
    while True:

        print("-----------------------------------------------------")
        print("Landmark Student management system (CLI APP)")
        print("-----------------------------------------------------")
        print()

        print("1. Add student")
        print("2. View students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        while True:
            answer = input("Enter your choice: ")
            if answer in ["1","2","3","4","5","6"]:
                break
            else:
                print("Invalid input. Please enter a valid option.")


        if answer == "1":
            add_student()
        elif answer == "2":
            view_student()
        elif answer == "3":
            search_student()

        elif answer == "4":
            update_student()

        elif answer == "5":
            delete_student()
        elif answer == "6":
            print("exiting program")
            break

        else:
            print("Invalid input")


if __name__ == "__main__":
    main()
