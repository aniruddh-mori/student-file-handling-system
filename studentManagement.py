FILE_NAME = "student.txt"

def add_student():
    roll = input("enter roll no :")
    
    with open(FILE_NAME, "r") as file:
        for line in file:
            old_roll, _, _ = line.strip().split(",")

            if old_roll == roll:
                print("Roll Number already exists!")
                return
    marks = input("Enter Marks :")
    name = input("enter student name :")

    with open (FILE_NAME,'a') as file:
        file.write(f"{roll},{name},{marks}\n")
    
    print("Student record add Succesfully")

def view_student():
    try:
        with open(FILE_NAME,"r") as file:
            print("\nRoll\tName\tMarks")
            print("-"*25)

            for line in file:
                roll,name,marks = line.strip().split(",")
                print(f"{roll}\t{name}\t{marks}")
    except FileNotFoundError:
        print("File Not Found. No student records yet.....")

def update_student():
    roll_no = input("Enter roll no :")
    found = False

    with open(FILE_NAME,"r") as f:
        lines = f.readlines()
    
    with open(FILE_NAME,"w") as f:
        for line in lines:
            roll,name,marks = line.strip().split(",")

            if roll_no == roll:
                name = input("enter new Name :")
                marks = input("enter new marks :")
                f.write(f"{roll},{name},{marks}\n")
                found = True
            else:
                f.write(line)
    if found:
        print("\n Student record updated succesfully")
    else:
        print("Student Not Found !!!!")

def delete_student():
    roll_no = input("Enter Roll no to delete student")
    found = False

    with open(FILE_NAME,"r") as f:
        lines = f.readlines()

    with open(FILE_NAME,"w") as f:
        for line in lines:
            roll,_,_ = line.strip().split(",")
            if (roll_no !=roll):
                f.write(line)
            else:
                found = True
        if (found):
            print("student record sucessfully deleted")
        else:
            print("student not found")

while True:
    print("\nStudent File Handling System")
    print("1] Add Student")
    print("2] View Student")
    print("3] Update Student")
    print("4] Delete Student")
    print("5] Exit")
    choice = int(input("enter your choice :"))

    if (choice == 1):
        add_student()
    elif (choice == 2):
        view_student()
    elif (choice == 3):
        update_student()
    elif (choice == 4):
       delete_student()
    elif (choice == 5):
        print("5] TaTa Bye Bye ")
        break
    else:
        print("invalid Choice")
        
