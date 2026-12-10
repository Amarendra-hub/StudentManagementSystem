from database import get_connection
from student import Student


class StudentManager:

    def add_student(self, name, age, course, marks):

        query = """
            INSERT INTO students (name, age, course, marks)
            VALUES (%s, %s, %s, %s)
            RETURNING student_id;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute(
                    query,
                    (name, age, course, marks)
                )

                student_id = cursor.fetchone()[0]

        print("Student added successfully. ID:", student_id)


    def display_students(self):

        query = """
            SELECT student_id, name, age, course, marks
            FROM students
            ORDER BY student_id;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute(query)
                records = cursor.fetchall()

        if not records:
            print("No students found.")
            return

        for record in records:

            student = Student(*record)
            student.display()


    def search_student(self, student_id):

        query = """
            SELECT student_id, name, age, course, marks
            FROM students
            WHERE student_id = %s;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute(query, (student_id,))
                record = cursor.fetchone()

        if record is None:
            print("Student not found.")
            return

        student = Student(*record)
        student.display()


    def delete_student(self, student_id):

        query = """
            DELETE FROM students
            WHERE student_id = %s
            RETURNING student_id;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute(query, (student_id,))
                deleted = cursor.fetchone()

        if deleted:
            print("Student deleted successfully.")

        else:
            print("Student not found.")


    def update_student(self, student_id, name, age, course, marks):

        query = """
            UPDATE students
            SET name = %s,
                age = %s,
                course = %s,
                marks = %s
            WHERE student_id = %s
            RETURNING student_id;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute(
                    query,
                    (name, age, course, marks, student_id)
                )

                updated = cursor.fetchone()

        if updated:
            print("Student updated successfully.")

        else:
            print("Student not found.")