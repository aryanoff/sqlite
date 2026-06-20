import sqlite3


DB_NAME = "students.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    with connect_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                class TEXT NOT NULL,
                marks REAL NOT NULL
            )
            """
        )


def add_student():
    try:
        student_id = int(input("Enter student ID: "))
        name = input("Enter student name: ").strip()
        student_class = input("Enter student class: ").strip()
        marks = float(input("Enter student marks: "))

        if not name or not student_class:
            print("Name and class cannot be empty.")
            return

        with connect_db() as conn:
            conn.execute(
                "INSERT INTO students (id, name, class, marks) VALUES (?, ?, ?, ?)",
                (student_id, name, student_class, marks),
            )
        print("Student record added successfully.")
    except ValueError:
        print("Invalid input. ID must be a number and marks must be numeric.")
    except sqlite3.IntegrityError:
        print("A student with this ID already exists.")


def view_students():
    with connect_db() as conn:
        students = conn.execute(
            "SELECT id, name, class, marks FROM students ORDER BY id"
        ).fetchall()

    if not students:
        print("No student records found.")
        return

    print("\nID\tName\t\tClass\tMarks")
    print("-" * 40)
    for student in students:
        print(f"{student[0]}\t{student[1]:<15}\t{student[2]}\t{student[3]}")


def search_student():
    try:
        student_id = int(input("Enter student ID to search: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    with connect_db() as conn:
        student = conn.execute(
            "SELECT id, name, class, marks FROM students WHERE id = ?",
            (student_id,),
        ).fetchone()

    if student:
        print("\nStudent Found")
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Class: {student[2]}")
        print(f"Marks: {student[3]}")
    else:
        print("Student record not found.")


def update_student():
    try:
        student_id = int(input("Enter student ID to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    with connect_db() as conn:
        student = conn.execute(
            "SELECT id FROM students WHERE id = ?",
            (student_id,),
        ).fetchone()

        if not student:
            print("Student record not found.")
            return

        name = input("Enter new student name: ").strip()
        student_class = input("Enter new student class: ").strip()

        try:
            marks = float(input("Enter new student marks: "))
        except ValueError:
            print("Invalid marks. Please enter a numeric value.")
            return

        if not name or not student_class:
            print("Name and class cannot be empty.")
            return

        conn.execute(
            "UPDATE students SET name = ?, class = ?, marks = ? WHERE id = ?",
            (name, student_class, marks, student_id),
        )
    print("Student record updated successfully.")


def delete_student():
    try:
        student_id = int(input("Enter student ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    with connect_db() as conn:
        cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))

    if cursor.rowcount:
        print("Student record deleted successfully.")
    else:
        print("Student record not found.")


def show_menu():
    print("\nStudent Record Management")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")


def main():
    create_table()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
