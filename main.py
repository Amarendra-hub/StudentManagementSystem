
from manager import (
    add_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student,
    get_average_marks
)


def read_student_details():
    name = input("Enter student name: ").strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    age = int(input("Enter age: "))

    if age <= 0:
        raise ValueError("Age must be greater than zero.")

    course = input("Enter course: ").strip()

    if not course:
        raise ValueError("Course cannot be empty.")

    marks = float(input("Enter marks (0-100): "))

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    return name, age, course, marks


def show_students():
    students = get_all_students()

    if not students:
        print("\nNo student records found.")
        return

    for student in students:
        student.display()


def search_student():
    student_id = int(input("Enter student ID: "))
    student = get_student_by_id(student_id)

    if student is None:
        print("Student not found.")
    else:
        student.display()


def add_new_student():
    name, age, course, marks = read_student_details()

    student_id = add_student(name, age, course, marks)

    print(f"Student added successfully. ID: {student_id}")


def edit_student():
    student_id = int(input("Enter student ID to update: "))

    existing_student = get_student_by_id(student_id)

    if existing_student is None:
        print("Student not found.")
        return

    print("Enter the new student details.")
    name, age, course, marks = read_student_details()

    updated = update_student(
        student_id, name, age, course, marks
    )

    if updated:
        print("Student updated successfully.")
    else:
        print("Student could not be updated.")


def remove_student():
    student_id = int(input("Enter student ID to delete: "))

    student = get_student_by_id(student_id)

    if student is None:
        print("Student not found.")
        return

    student.display()

    confirmation = input(
        "Are you sure you want to delete this student? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        if delete_student(student_id):
            print("Student deleted successfully.")
        else:
            print("Student could not be deleted.")
    else:
        print("Deletion cancelled.")


def show_average():
    average = get_average_marks()

    if average is None:
        print("No marks available.")
    else:
        print(f"Average marks: {average:.2f}")


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by ID")
        print("4. Update student")
        print("5. Delete student")
        print("6. Calculate average marks")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_new_student()

            elif choice == "2":
                show_students()

            elif choice == "3":
                search_student()

            elif choice == "4":
                edit_student()

            elif choice == "5":
                remove_student()

            elif choice == "6":
                show_average()

            elif choice == "7":
                print("Thank you for using the application.")
                break

            else:
                print("Invalid choice. Select 1-7.")

        except ValueError as error:
            print("Invalid input:", error)

        except Exception as error:
            print("An application or database error occurred:", error)


if __name__ == "__main__":
    main()
