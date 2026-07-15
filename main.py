from student import StudentManagementSystem

sms = StudentManagementSystem()

while True:
    print("="*30)
    print("Student Management System".center(30))
    print("="*30)
    print("\n1. Add\n2. View All \n3. Search \n4. Update \n5. Delete \n6. Topper \n7. Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        name = input("Enter Name: ")
        rollno = input("Enter Roll No: ")
        marks = float(input("Enter Marks: "))
        sms.add_student(name, rollno, marks)

    elif choice == '2':
        sms.view_all_students()

    elif choice == '3':
        rollno = input("Enter Roll No to search: ")
        sms.search_student(rollno)

    elif choice == '4':
        rollno = input("Enter Roll No: ")
        new_marks = float(input("Enter New Marks: "))
        sms.update_marks(rollno, new_marks)

    elif choice == '5':
        rollno = input("Enter Roll No to delete: ")
        sms.delete_student(rollno)

    elif choice == '6':
        sms.show_topper()

    elif choice == '7':
        print("Goodbye!")
        break
