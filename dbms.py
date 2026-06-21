name_list = []
roll_list = []

while True:
    print("\n1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")

        name_list.append(name)
        roll_list.append(roll)

        print("Student added")

    elif choice == "2":
        print("\nStudent Records")
        
        for i in range(len(name_list)):
            print("Name:", name_list[i])
            print("Roll No:", roll_list[i])
            print()

    elif choice == "3":
        print("Program ended")
        break

    else:
        print("Wrong choice")