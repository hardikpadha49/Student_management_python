class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def get_grade(self):
        if 90 <= self.marks <= 100:
            return "A+"
        elif 80 <= self.marks <= 89:
            return "A"
        elif 70 <= self.marks <= 79:
            return "B"
        elif 60 <= self.marks <= 69:
            return "C"
        elif 50 <= self.marks <= 59:
            return "D"
        elif 0 <= self.marks <= 49:
            return "Fail"
        else:
            return "Invalid Marks"

    def display_details(self):
        print(f"Roll No : {self.rollno}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {self.get_grade()}")  

class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, name, rollno, marks):
        for student in self.students:
            if student.rollno == rollno:
                print("Error: Student with this Roll No already exists!")
                return
        new_student = Student(name, rollno, marks)
        self.students.append(new_student)
        print("Student added successfully!")

    def view_all_students(self):
        if not self.students:
            print("No student records found.")
            return
        print("\n--- Student Records ---")
        for student in self.students:
            student.display_details()
            print("-" * 20)  
        print("------------------------")

    def search_student(self, rollno):
        for student in self.students:
            if student.rollno == rollno:
                print("\n--- Student Found ---")
                student.display_details()
                print("---------------------")
                return
        print("Student not found.")

    def update_marks(self, rollno, new_marks):
        for student in self.students:
            if student.rollno == rollno:
                student.marks = new_marks
                print("Marks updated successfully!")
                return
        print("Student not found.")

    def delete_student(self, rollno):
        for student in self.students:
            if student.rollno == rollno:
                self.students.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found.")

    def show_topper(self):
        if not self.students:
            print("No student records to evaluate.")
            return
        topper = max(self.students, key=lambda student: student.marks)
        print("\n--- Topper Details ---")
        topper.display_details()
        print("----------------------")
