import json


try:
    with open("main.txt", "r") as file:
        student = json.load(file)
except:
    student = {}

def save_data():
    with open("main.txt", "w") as file:
        json.dump(student, file)



while True:
    print("\n ----------STUDENT MANAGER APP -------")
    print("1. ADD STUDENT")
    print("2. VIEW STUDENT")
    print("3. CHECK RESULT")
    print("4. UPDATE RESULT")
    print("5. DELETE STUDENT")
    print("6. EXIT")

    choice = input("Enter your choice")

    # Add student
    if choice == "1":
        name = input("Enter Student name").capitalize()
        marks = int(input("Enter student marks"))
        student[name] = marks
        save_data()

    # View student
    elif choice == "2":
        if not student:
            print("No student fount")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # Check result
    elif choice == "3":
        name = input("enter student name").capitalize()

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("pass")
            else:
                print("fail")

        else:
            print("Student not found:")

    #update data
    
    elif choice == "4":

        name = input("Enter student name: ").capitalize()

        if name in student:

            new_name = input("Enter new student name: ").capitalize()
            new_marks = int(input("Enter new marks: "))

            del student[name]      # old data remove
            student[new_name] = new_marks   # new data add

            save_data()

            print("Updated Successfully")

        else:
            print("Name not found")

        
    elif choice == "5":
        name = input("Enter student name: ").capitalize()

        if name in student:
            del student[name]

            save_data()

            print("Updated Successfully")

        else:
            print("name  not found:")

    # Exit app
    elif choice == "6":
        print("exit this app:")
        break

    else:
        print("In-Valid Input")

