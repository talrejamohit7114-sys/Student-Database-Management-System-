from database import connect_db, add_student, view_students, update_student, delete_student

def main():
    conn = connect_db()
    while True:
        print("\n--- Student Database Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            roll_no = int(input("Enter roll number: "))
            name = input("Enter name: ")
            grade = input("Enter grade: ")
            attendance = int(input("Enter attendance: "))
            add_student(conn, roll_no, name, grade, attendance)
            print("✅ Student added successfully!")
        elif choice == "2":
            students = view_students(conn)
            if students:
                print("\nRoll No | Name | Grade | Attendance")
                print("-"*35)
                for s in students:
                    print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]}")
            else:
                print("No students found.")
        elif choice == "3":
            roll_no = int(input("Enter roll number to update: "))
            name = input("Enter new name (leave blank to skip): ") or None
            grade = input("Enter new grade (leave blank to skip): ") or None
            attendance_input = input("Enter new attendance (leave blank to skip): ")
            attendance = int(attendance_input) if attendance_input else None
            update_student(conn, roll_no, name, grade, attendance)
            print("✅ Student updated successfully!")
        elif choice == "4":
            roll_no = int(input("Enter roll number to delete: "))
            delete_student(conn, roll_no)
            print("✅ Student deleted successfully!")
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
  import sqlite3

def connect_db():
    """Connect to SQLite database and create students table if it doesn't exist."""
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            roll_no INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            grade TEXT,
            attendance INTEGER
        )
    ''')
    conn.commit()
    return conn

def add_student(conn, roll_no, name, grade, attendance):
    """Add a new student to the database."""
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (roll_no, name, grade, attendance) VALUES (?, ?, ?, ?)",
                   (roll_no, name, grade, attendance))
    conn.commit()

def view_students(conn):
    """Return all students from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

def update_student(conn, roll_no, name=None, grade=None, attendance=None):
    """Update student details."""
    cursor = conn.cursor()
    if name:
        cursor.execute("UPDATE students SET name=? WHERE roll_no=?", (name, roll_no))
    if grade:
        cursor.execute("UPDATE students SET grade=? WHERE roll_no=?", (grade, roll_no))
    if attendance is not None:
        cursor.execute("UPDATE students SET attendance=? WHERE roll_no=?", (attendance, roll_no))
    conn.commit()

def delete_student(conn, roll_no):
    """Delete a student from the database."""
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
    conn.commit()
  # No external packages required; SQLite is built-in
  # Student Database Management System (Python + SQLite)

This is a simple database management application built using Python and SQLite. It allows users to efficiently manage student records such as roll number, name, grade, and attendance.

## Features
- Add student records
- View all students
- Update student information
- Delete student records

## How to Run
1. Clone this repository:
2. Navigate to the project folder:
3. Run the main program:
