
from database import get_connection
from student import Student


def add_student(name, age, course, marks):
    query = """
        INSERT INTO students (name, age, course, marks)
        VALUES (%s, %s, %s, %s)
        RETURNING student_id;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (name, age, course, marks))
            result = cursor.fetchone()
            return result[0]


def get_all_students():
    query = """
        SELECT student_id, name, age, course, marks
        FROM students
        ORDER BY student_id;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            records = cursor.fetchall()

    return [Student(*record) for record in records]


def get_student_by_id(student_id):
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
        return None

    return Student(*record)


def update_student(student_id, name, age, course, marks):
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
            result = cursor.fetchone()

    return result is not None


def delete_student(student_id):
    query = """
        DELETE FROM students
        WHERE student_id = %s
        RETURNING student_id;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (student_id,))
            result = cursor.fetchone()

    return result is not None


def get_average_marks():
    query = """
        SELECT AVG(marks)
        FROM students;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            result = cursor.fetchone()

    return result[0]
