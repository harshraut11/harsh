import os
import json

# ── File to store records ─────────────────────────────────────────────────────
DATA_FILE = "students.json"

# ── Load & Save ───────────────────────────────────────────────────────────────
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)

# ── Display helpers ───────────────────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def line():
    print("-" * 50)

def header(title):
    clear()
    line()
    print(f"   {title}")
    line()

def calc_grade(avg):
    if avg >= 90: return "A+"
    elif avg >= 80: return "A"
    elif avg >= 70: return "B"
    elif avg >= 60: return "C"
    elif avg >= 50: return "D"
    else: return "F"

def show_student(roll, data):
    avg   = sum(data["marks"]) / len(data["marks"])
    grade = calc_grade(avg)
    print(f"  Roll No : {roll}")
    print(f"  Name    : {data['name']}")
    print(f"  Age     : {data['age']}")
    print(f"  Course  : {data['course']}")
    subjects = ["Maths", "Science", "English", "Computer", "Hindi"]
    for i, m in enumerate(data["marks"]):
        print(f"  {subjects[i]:<10}: {m}")
    print(f"  Average : {avg:.2f}")
    print(f"  Grade   : {grade}")

# ── 1. Add Student ────────────────────────────────────────────────────────────
def add_student(students):
    header("ADD NEW STUDENT")
    roll = input("  Enter Roll No : ").strip()
    if roll in students:
        print("\n  Roll No already exists!")
        input("  Press Enter to go back...")
        return

    name   = input("  Enter Name    : ").strip()
    age    = input("  Enter Age     : ").strip()
    course = input("  Enter Course  : ").strip()

    subjects = ["Maths", "Science", "English", "Computer", "Hindi"]
    marks = []
    print("\n  Enter marks (0-100) for each subject:")
    for sub in subjects:
        while True:
            m = input(f"    {sub}: ").strip()
            if m.isdigit() and 0 <= int(m) <= 100:
                marks.append(int(m))
                break
            print("    Invalid! Enter 0-100.")

    students[roll] = {"name": name, "age": age, "course": course, "marks": marks}
    save_data(students)
    print("\n  Student added successfully!")
    input("  Press Enter to continue...")

# ── 2. View All Students ──────────────────────────────────────────────────────
def view_all(students):
    header("ALL STUDENTS")
    if not students:
        print("  No records found.")
        input("\n  Press Enter to go back...")
        return

    print(f"  {'Roll':<8} {'Name':<20} {'Course':<15} {'Avg':<8} {'Grade'}")
    line()
    for roll, data in students.items():
        avg   = sum(data["marks"]) / len(data["marks"])
        grade = calc_grade(avg)
        print(f"  {roll:<8} {data['name']:<20} {data['course']:<15} {avg:<8.2f} {grade}")
    line()
    print(f"  Total Students: {len(students)}")
    input("\n  Press Enter to go back...")

# ── 3. Search Student ─────────────────────────────────────────────────────────
def search_student(students):
    header("SEARCH STUDENT")
    roll = input("  Enter Roll No to search: ").strip()
    if roll in students:
        line()
        show_student(roll, students[roll])
        line()
    else:
        print("  Student not found!")
    input("\n  Press Enter to go back...")

# ── 4. Update Student ─────────────────────────────────────────────────────────
def update_student(students):
    header("UPDATE STUDENT")
    roll = input("  Enter Roll No to update: ").strip()
    if roll not in students:
        print("  Student not found!")
        input("  Press Enter to go back...")
        return

    print(f"\n  Updating record for: {students[roll]['name']}")
    print("  (Press Enter to keep existing value)\n")

    name   = input(f"  Name [{students[roll]['name']}]: ").strip()
    age    = input(f"  Age  [{students[roll]['age']}]: ").strip()
    course = input(f"  Course [{students[roll]['course']}]: ").strip()

    if name:   students[roll]["name"]   = name
    if age:    students[roll]["age"]    = age
    if course: students[roll]["course"] = course

    update_marks = input("\n  Update marks? (y/n): ").strip().lower()
    if update_marks == "y":
        subjects = ["Maths", "Science", "English", "Computer", "Hindi"]
        marks = []
        for sub in subjects:
            while True:
                m = input(f"    {sub}: ").strip()
                if m.isdigit() and 0 <= int(m) <= 100:
                    marks.append(int(m))
                    break
                print("    Invalid! Enter 0-100.")
        students[roll]["marks"] = marks

    save_data(students)
    print("\n  Record updated successfully!")
    input("  Press Enter to continue...")

# ── 5. Delete Student ─────────────────────────────────────────────────────────
def delete_student(students):
    header("DELETE STUDENT")
    roll = input("  Enter Roll No to delete: ").strip()
    if roll not in students:
        print("  Student not found!")
        input("  Press Enter to go back...")
        return

    print(f"\n  Name: {students[roll]['name']}")
    confirm = input("  Are you sure? (yes/no): ").strip().lower()
    if confirm == "yes":
        del students[roll]
        save_data(students)
        print("  Record deleted successfully!")
    else:
        print("  Deletion cancelled.")
    input("  Press Enter to continue...")

# ── 6. Top Performers ─────────────────────────────────────────────────────────
def top_performers(students):
    header("TOP PERFORMERS")
    if not students:
        print("  No records found.")
        input("\n  Press Enter to go back...")
        return

    ranked = sorted(students.items(),
                    key=lambda x: sum(x[1]["marks"]) / len(x[1]["marks"]),
                    reverse=True)

    print(f"  {'Rank':<6} {'Name':<20} {'Average':<10} {'Grade'}")
    line()
    for rank, (roll, data) in enumerate(ranked, 1):
        avg   = sum(data["marks"]) / len(data["marks"])
        grade = calc_grade(avg)
        print(f"  {rank:<6} {data['name']:<20} {avg:<10.2f} {grade}")
    line()
    input("\n  Press Enter to go back...")

# ── Main Menu ─────────────────────────────────────────────────────────────────
def main():
    students = load_data()
    while True:
        header("STUDENT RECORD MANAGEMENT SYSTEM")
        print("  1. Add Student")
        print("  2. View All Students")
        print("  3. Search Student")
        print("  4. Update Student")
        print("  5. Delete Student")
        print("  6. Top Performers")
        print("  7. Exit")
        line()
        choice = input("  Enter your choice (1-7): ").strip()

        if   choice == "1": add_student(students)
        elif choice == "2": view_all(students)
        elif choice == "3": search_student(students)
        elif choice == "4": update_student(students)
        elif choice == "5": delete_student(students)
        elif choice == "6": top_performers(students)
        elif choice == "7":
            clear()
            print("\n  Thank you! Goodbye.\n")
            break
        else:
            print("  Invalid choice! Enter 1-7.")
            input("  Press Enter to try again...")

# ── Run ───────────────────────────────────────────────────────────────────────
main()