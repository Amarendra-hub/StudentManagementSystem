import psycopg

from manager import StudentManager


manager = StudentManager()


def get_student_details():

    name = input("Enter student name: ").strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    age = int(input("Enter age: "))

    if age <= 0:
        raise ValueError("Age must be greater than zero.")

    course = input("Enter course: ").strip()

    if not course:
        raise ValueError("Course cannot be empty.")

    marks = float(input("Enter marks: "))

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    return name, age, course, marks


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                details = get_student_details()
                manager.add_student(*details)

            elif choice == "2":

                manager.display_students()

            elif choice == "3":

                student_id = int(input("Enter student ID: "))
                manager.search_student(student_id)

            elif choice == "4":

                student_id = int(input("Enter student ID: "))
                details = get_student_details()

                manager.update_student(student_id, *details)

            elif choice == "5":

                student_id = int(input("Enter student ID: "))
                manager.delete_student(student_id)

            elif choice == "6":

                print("Application closed.")
                break

            else:

                print("Invalid choice. Try again.")

        except ValueError as error:

            print("Input error:", error)

        except psycopg.Error as error:

            print("Database error:", error)


if __name__ == "__main__":
    main()