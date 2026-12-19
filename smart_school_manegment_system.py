class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

    def show_role(self):
        print("I am a person")


class Student(Person):

    def __init__(self, name, age, student_id, grade, marks):
        super().__init__(name, age)

        self.student_id = student_id
        self.grade = grade
        self.__marks = 0

        if not self.set_marks(marks):
            raise ValueError("Marks must be between 0 and 100")

    def show_info(self):
        print("\n--- Student Information ---")
        print("School:", School.school_name)
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Grade:", self.grade)
        print("Marks:", self.__marks)

    def show_role(self):
        print("I am a Student")

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):

        if 0 <= marks <= 100:
            self.__marks = marks
            return True

        return False


class Teacher(Person):

    def __init__(self, name, age, teacher_id, subject):
        super().__init__(name, age)

        self.teacher_id = teacher_id
        self.subject = subject

    def show_info(self):
        print("\n Teacher Information ")
        print("School:", School.school_name)
        print("Teacher Name:", self.name)
        print("Age:", self.age)
        print("Teacher ID:", self.teacher_id)
        print("Subject:", self.subject)

    def show_role(self):
        print("I am a Teacher")


class School:

    school_name = "Learnix School"

    def __init__(self):
        self.students = []
        self.teachers = []

    def add_student(self, student):

        for s in self.students:
            if s.student_id == student.student_id:
                print("Student ID already exists")
                return False

        self.students.append(student)
        print("Student added successfully")
        return True

    def add_teacher(self, teacher):

        for t in self.teachers:
            if t.teacher_id == teacher.teacher_id:
                print("Teacher ID already exists")
                return False

        self.teachers.append(teacher)
        print("Teacher added successfully")
        return True

    def show_all_students(self):

        print("\n ALL STUDENTS ")

        if not self.students:
            print("No students found")
            return

        for student in self.students:
            student.show_info()

    def show_all_teachers(self):

        print("\nALL TEACHERS")

        if not self.teachers:
            print("No teachers found")
            return

        for teacher in self.teachers:
            teacher.show_info()

    def search_student(self, student_id):

        for student in self.students:

            if student.student_id == student_id:
                print("\nStudent Found")
                student.show_info()
                return student

        print("Student Not Found")
        return None

    def search_teacher(self, teacher_id):

        for teacher in self.teachers:

            if teacher.teacher_id == teacher_id:
                print("\nTeacher Found")
                teacher.show_info()
                return teacher

        print("Teacher Not Found")
        return None

    def show_school_name(self):
        print("School Name:", School.school_name)

    def show_all_information(self):

        self.show_school_name()
        print("Total Students:", len(self.students))
        print("Total Teachers:", len(self.teachers))

        self.show_all_students()
        self.show_all_teachers()

    def show_all_roles(self):

        people = self.students + self.teachers

        if not people:
            print("No students or teachers found")
            return

        for person in people:
            person.show_role()


school = School()



while True:



    print("1. Add Student")
    print("2. Add Teacher")
    print("3. Show All Students")
    print("4. Show All Teachers")
    print("5. Search Student")
    print("6. Search Teacher")
    print("7. Update Student Marks")
    print("8. Show Student Marks")
    print("9. Show All Student and Teacher Roles")
    print("10. Show School Information")
    print("11. Exit")



    choice = input("Enter your choice (1-11): ").strip()

    if choice == "1":

        try:
            name = input("Enter Student Name: ").strip()
            age = int(input("Enter Age: "))
            student_id = input("Enter Student ID: ").strip()
            grade = input("Enter Grade: ").strip()
            marks = float(input("Enter Marks: "))

            if not name or not student_id or not grade:
                print("Name, ID and Grade cannot be empty")

            elif age <= 0:
                print("Age must be greater than 0")

            else:
                student = Student(
                    name, age, student_id, grade, marks
                )
                school.add_student(student)

        except ValueError:
            print("Invalid Input Please enter correct values")

    elif choice == "2":

        try:
            name = input("Enter Teacher Name: ")
            age = int(input("Enter Age: "))
            teacher_id = input("Enter Teacher ID: ")
            subject = input("Enter Subject: ")

            if not name or not teacher_id or not subject:
                print("Name, ID and Subject cannot be empty")

            elif age <= 0:
                print("Age must be greater than 0")

            else:
                teacher = Teacher(
                    name, age, teacher_id, subject
                )
                school.add_teacher(teacher)

        except ValueError:
            print("Invalid Input Please enter a valid age")

    elif choice == "3":

        school.show_all_students()

    elif choice == "4":

        school.show_all_teachers()

    elif choice == "5":

        student_id = input("Enter Student ID: ")
        school.search_student(student_id)

    elif choice == "6":

        teacher_id = input("Enter Teacher ID: ")
        school.search_teacher(teacher_id)

    elif choice == "7":

        student_id = input("Enter Student ID: ")
        student = school.search_student(student_id)

        if student is not None:

            try:
                marks = float(input("Enter New Marks: "))

                if student.set_marks(marks):
                    print("Marks updated successfully!")
                else:
                    print("Invalid Marks! Enter marks between 0 and 100.")

            except ValueError:
                print("Invalid Input! Please enter a number.")

    elif choice == "8":

        student_id = input("Enter Student ID: ")
        student = school.search_student(student_id)

        if student is not None:
            print("Student Marks:", student.get_marks())

    elif choice == "9":

        school.show_all_roles()

    elif choice == "10":

        print("\n SCHOOL INFORMATION")
        school.show_all_information()

    elif choice == "11":

        print("\nThank you for using Learnix School")
        
        break

    else:

        print("Invalid Choice! Please select 1 to 11.")
