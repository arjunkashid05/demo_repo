import csv
import os
import matplotlib.pyplot as plt
import json

FILENAME = "students.csv"

# Ensure the CSV file exists
def initialize_csv():
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode="w", newline="") as file:
            csv.writer(file).writerow(["ID", "Name", "Class", "Test Score", "Attendance", "Extracurricular"])

# Add a new student
def add_student():
    with open(FILENAME, mode="a", newline="") as file:
        csv.writer(file).writerow([
            input("Enter Student ID: "),
            input("Enter Name: "),
            input("Enter Class: "),
            input("Enter Test Score (out of 100): "),
            input("Enter Attendance Percentage: "),
            input("Enter Extracurricular Activity: ")
        ])
        print("\nStudent added successfully!\n")

# View all students
def view_students():
    try:
        with open(FILENAME, mode="r") as file:
            rows = list(csv.reader(file))
            if len(rows) > 1:
                print("\n{:<10} {:<20} {:<10} {:<12} {:<15} {:<20}".format(
                    "ID", "Name", "Class", "Score", "Attendance", "Activity"))
                print("-" * 87)
                for row in rows[1:]:
                    print("{:<10} {:<20} {:<10} {:<12} {:<15} {:<20}".format(*row))
            else:
                print("\nNo records found.\n")
    except FileNotFoundError:
        print("\nNo records found.\n")

# Analyze student performance
def analyze_performance():
    try:
        with open(FILENAME, mode="r") as file:
            students = list(csv.reader(file))[1:]
            if students:
                names = [row[1] for row in students]
                scores = [float(row[3]) for row in students]
                attendance = [float(row[4]) for row in students]

                plt.figure(figsize=(10,6))
                plt.bar(names, scores, color='blue', label='Test Scores', alpha=0.7)
                plt.plot(names, attendance, color='orange', marker='o', label='Attendance %', linestyle='dashed', linewidth=2)
                plt.xlabel('Students')
                plt.ylabel('Scores / Attendance')
                plt.title('Student Performance')
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                plt.legend()
                plt.grid(True)
                plt.show()
            else:
                print("\nNo records to analyze.\n")
    except FileNotFoundError:
        print("\nNo records found.\n")

# Search for a student
def search_student():
    try:
        search_term = input("\nEnter Student ID or Name: ").strip().lower()
        with open(FILENAME, mode="r") as file:
            for row in csv.reader(file):
                if search_term in (row[0].lower(), row[1].lower()):
                    print("\n{:<10} {:<20} {:<10} {:<12} {:<15} {:<20}".format(
                        "ID", "Name", "Class", "Score", "Attendance", "Activity"))
                    print("-" * 87)
                    print("{:<10} {:<20} {:<10} {:<12} {:<15} {:<20}".format(*row))
                    return
        print("\nNo student found.\n")
    except FileNotFoundError:
        print("\nNo records found.\n")

# Delete a student
def delete_student():
    try:
        student_id = input("\nEnter Student ID to delete: ").strip()
        with open(FILENAME, mode="r") as file:
            rows = list(csv.reader(file))
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            found = False
            for row in rows:
                if row[0] == student_id:
                    found = True
                else:
                    writer.writerow(row)
        print("\nStudent deleted." if found else "Student not found.\n")
    except FileNotFoundError:
        print("\nNo records found.\n")

# Export summary as a JSON file
def export_summary():
    try:
        with open(FILENAME, mode="r") as file:
            students = list(csv.reader(file))[1:]
            if students:
                scores = [float(row[3]) for row in students]
                attendance = [float(row[4]) for row in students]
                avg_score = sum(scores) / len(scores)
                avg_attendance = sum(attendance) / len(attendance)
                top_scorer = max(students, key=lambda x: float(x[3]))

                summary = {
                    "Average Score": avg_score,
                    "Average Attendance": avg_attendance,
                    "Top Scorer": {
                        "Name": top_scorer[1],
                        "Score": float(top_scorer[3])
                    },
                    "Total Students": len(students)
                }

                with open("student_summary.json", mode="w") as report:
                    json.dump(summary, report, indent=4)
                    print("\nSummary exported to student_summary.json.\n")
            else:
                print("\nNo records to export.\n")11
    except FileNotFoundError:
        print("\nNo records found.\n")

# Main menu
def main():
    initialize_csv()
    print("---------------------------------------------- Student Performance Tracker ----------------------------------------------")
    while True:
        print('''\n                                 1. Add Student                  2. View Students
                                 3. Analyze student detail       4. Search student 
                                 5. Delete particular student    6. Export student data
                                 7. Exit''')
        choice = input("\nEnter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            analyze_performance()
        elif choice == "4":
            search_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            export_summary()
        elif choice == "7":
            print("\nGoodbye!\n")
            break
        else:
            print("\nInvalid choice.\n")

if __name__ == "__main__":
    main()
