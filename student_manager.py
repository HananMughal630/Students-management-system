import json
import os
import csv
from collections import Counter
class Student:
    def __init__(self, student_id, name, age, grade, email):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
    def to_dict(self):
        return{
            "id" : self.student_id,
            "name" : self.name,
            "age" : self.age,
            "grade" : self.grade,
            "email" : self.email
        }
class StudentManager:
    def __init__(self, filename = "students.json"):
        self.filename = filename
        self.students = []
        self.load_data()
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)
                    self.students = [Student(**s) for s in data]
            except json.JSONDecodeError:
                self.students = []
        else:
            self.students = []
    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)
    def add_student(self, student):
        if any(s.student_id == student.student_id for s in self.students):
            print("❌ Student with this ID already exists.")
        else:
            self.students.append(student)
            self.save_data()
            print("✅ Student added successfully.")
    def view_students(self):
        if not self.students:
            print("No student records found.")
            return
        for s in self.students:
            print(f"ID: {s.student_id} | Name: {s.name} | Age: {s.age} | Grade: {s.grade} | Email: {s.email}")
    
    def search_student(self, keyword):
        results = [s for s in self.students if keyword.lower() in s.name.lower() or keyword == s.student_id]
        if results:
            for s in results:
                print(f"ID: {s.student_id} | Name: {s.name} | Age: {s.age} | Grade: {s.grade} | Email: {s.email}")
        else:
            print("No matching student found.")
    def update_student(self, student_id, **kwargs):
        for s in self.students:
            if s.student_id == student_id:
                s.name = kwargs.get("name", s.name)
                s.age = kwargs.get("age", s.age)
                s.grade = kwargs.get("grade", s.grade)
                s.email = kwargs.get("email", s.email)
                self.save_data()
                print("✅ Student updated successfully.")
                return
        print("❌ Student not found.")
    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_data()
                print("🗑️ Student deleted successfully.")
                return
        print("❌ Student not found.")
    def export_to_csv(self, filename="students_export.csv"):
        """Export all student data to a CSV file."""
        if not self.students:
            print("⚠️ No students to export.")
            return

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Grade", "Email"])
            for s in self.students:
                writer.writerow([s.student_id, s.name, s.age, s.grade, s.email])

        print(f"✅ All student records exported successfully to '{filename}'.")

    def view_statistics(self):
        """Display summary statistics of student data."""
        if not self.students:
            print("⚠️ No student records found.")
            return

        total_students = len(self.students)
        ages = [int(s.age) for s in self.students if str(s.age).isdigit()]
        avg_age = sum(ages) / len(ages) if ages else 0

        grades = [s.grade for s in self.students]
        grade_distribution = Counter(grades)

        print("\n===== 📊 Student Statistics =====")
        print(f"👥 Total Students: {total_students}")
        print(f"📈 Average Age: {avg_age:.2f}")
        print("\n🎓 Grade Distribution:")
        for grade, count in grade_distribution.items():
            print(f"   {grade}: {count} student(s)")