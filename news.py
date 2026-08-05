students = {}

def show_menu():
    print("\n--- Student Record System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

def add_student():
    rid = input("Enter Roll No : ").strip()
    if rid in students:
        print("Roll No already exists!"); return
    name  = input("Enter Name    : ").strip()
    marks = input("Enter Marks   : ").strip()
    grade = "A" if int(marks)>=80 else "B" if int(marks)>=60 else "C" if int(marks)>=40 else "F"
    students[rid] = {"Name": name, "Marks": marks, "Grade": grade}
    print(f"Student '{name}' added successfully!")

def view_all():
    if not students:
        print("No records found."); return
    print(f"\n{'Roll':<8} {'Name':<20} {'Marks':<8} {'Grade'}")
    print("-" * 42)
    for rid, s in students.items():
        print(f"{rid:<8} {s['Name']:<20} {s['Marks']:<8} {s['Grade']}")

def search_student():
    rid = input("Enter Roll No to search: ").strip()
    if rid in students:
        s = students[rid]
        print(f"\nRoll: {rid} | Name: {s['Name']} | Marks: {s['Marks']} | Grade: {s['Grade']}")
    else:
        print("Student not found!")

def delete_student():
    rid = input("Enter Roll No to delete: ").strip()
    if rid in students:
        print(f"Deleted: {students.pop(rid)['Name']}")
    else:
        print("Student not found!")

# ── Main Loop ─────────────────────────────────────────────────────────────────
while True:
    show_menu()
    choice = input("Choose option (1-5): ").strip()
    if   choice == "1": add_student()
    elif choice == "2": view_all()
    elif choice == "3": search_student()
    elif choice == "4": delete_student()
    elif choice == "5": print("Goodbye!"); break
    else: print("Invalid choice! Enter 1-5.")