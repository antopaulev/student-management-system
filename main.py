from models.student import Student

students=[]

while True:
    print("\n=====Student Management System=====")
    print(f"\n1.Add Student to the Database")
    print(f"2.Display all students")
    print(f"3.Exit")

    choice = int(input("\nEnter your choice :"))

    if choice == 1:

        name = str(input("\nEnter your name:"))
        usn = int(input("Enter your usn:"))

        marks = []
        n = int(input("Enter the number of subject:"))
        for j in range(n):
            mark = int(input(f"Enter the marks of subject {j+1}: "))
            marks.append(mark)

        s1 = Student(name, usn, marks)
        students.append(s1)

    elif choice == 2:
        if not students:
            print("No Student have been added to the Database")
        else:
            for s in students:
                s.display_details()
                print("---------")

    elif choice == 3:
        print("\nExiting the Program")
        break
    
    else:
        print("Invalid option !!,try again later")