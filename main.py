from student_manager import Student, StudentManager
from login_system import LoginSystem

def main():
    login_sys = LoginSystem()

    print("===== 🔐 Admin Login =====")
    if not login_sys.admin_data:
        print("No admin account found. Please register one.")
        username = input("Create username: ")
        password = input("Create password: ")
        login_sys.register(username, password)

    # Login process
    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")
        if login_sys.login(username, password):
            break
        else:
            print("Try again.\n")

    # Student management after login
    manager = StudentManager()

    while True:
        print("\n===== 🎓 Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Logout & Exit")
        print("7. Export Students to CSV")
        print("8. View Statistics")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            student_id = input("Enter ID: ")
            name = input("Enter name: ")
            age = input("Enter age: ")
            grade = input("Enter grade: ")
            email = input("Enter email: ")
            manager.add_student(Student(student_id, name, age, grade, email))

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            keyword = input("Enter student ID or name: ")
            manager.search_student(keyword)

        elif choice == "4":
            student_id = input("Enter student ID to update: ")
            name = input("New name (leave blank to keep same): ")
            age = input("New age (leave blank to keep same): ")
            grade = input("New grade (leave blank to keep same): ")
            email = input("New email (leave blank to keep same): ")
            manager.update_student(
                student_id,
                name=name if name else None,
                age=age if age else None,
                grade=grade if grade else None,
                email=email if email else None,
            )

        elif choice == "5":
            student_id = input("Enter student ID to delete: ")
            manager.delete_student(student_id)

        elif choice == "6":
            print("👋 Logged out successfully. Goodbye!")
            break
        elif choice == "7":
            manager.export_to_csv()

        elif choice == "8":
            manager.view_statistics()

        else:
            print("⚠️ Invalid choice. Please try again.")
        
        
if __name__ == "__main__":
    main()
