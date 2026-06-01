# William Mills
# CIS261
# WK10 VIBE Coding
# Student Grade Calculator

FILE_NAME = "student_grades.txt"


def load_records(filename):
    records = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: Skipping invalid record on line {line_number}.")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    record = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                except ValueError:
                    print(f"Warning: Skipping record with invalid numbers on line {line_number}.")
                    continue
                records.append(record)
    except FileNotFoundError:
        print(f"No existing records found. A new file will be created as needed: {filename}")
    except IOError as e:
        print(f"Error loading records from {filename}: {e}")
    return records


def save_records(records, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in records:
                line = (
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
                file.write(line)
        print(f"Saved {len(records)} records to {filename}.")
    except IOError as e:
        print(f"Error saving records to {filename}: {e}")


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3.0


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def prompt_float(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value.upper() == "ESC":
            return None
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Please enter a valid score or type ESC to return.")


def add_student(records):
    print("\nAdd New Student Record")
    name = input("Student name (or type ESC to cancel): ").strip()
    if name.upper() == "ESC":
        return
    student_id = input("Student ID (or type ESC to cancel): ").strip()
    if student_id.upper() == "ESC":
        return

    test1 = prompt_float("Test 1 score: ")
    if test1 is None:
        return
    test2 = prompt_float("Test 2 score: ")
    if test2 is None:
        return
    test3 = prompt_float("Test 3 score: ")
    if test3 is None:
        return

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    records.append(student)
    print(f"Student '{name}' added successfully with average {average:.2f} and grade {grade}.")


def display_students(records):
    if not records:
        print("No student records to display.")
        return

    print("\nStudent Records")
    print("=" * 80)
    header = (
        f"{'Name':20} | {'ID':10} | {'Test1':7} | {'Test2':7} | {'Test3':7} | {'Average':8} | {'Grade':5}"
    )
    print(header)
    print("-" * 80)
    for s in records:
        print(
            f"{s['name']:20} | {s['id']:10} | {s['test1']:7.2f} | {s['test2']:7.2f} | {s['test3']:7.2f} | {s['average']:8.2f} | {s['grade']:5}"
        )
    print("=" * 80)


def class_statistics(records):
    if not records:
        print("No student records available for class statistics.")
        return

    averages = [student["average"] for student in records]
    highest = max(averages)
    lowest = min(averages)
    class_avg = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("=" * 30)
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_avg:.2f}")
    print("=" * 30)


def search_student(records):
    search_name = input("Enter student name to search (case-insensitive, or ESC to cancel): ").strip()
    if search_name.upper() == "ESC":
        return

    matches = [s for s in records if search_name.lower() in s["name"].lower()]
    if not matches:
        print(f"No students found matching '{search_name}'.")
        return

    print(f"Found {len(matches)} student(s):")
    print("-" * 80)
    for s in matches:
        print(
            f"Name: {s['name']}, ID: {s['id']}, Test1: {s['test1']:.2f}, Test2: {s['test2']:.2f}, "
            f"Test3: {s['test3']:.2f}, Average: {s['average']:.2f}, Grade: {s['grade']}"
        )
    print("-" * 80)


def main():
    print("Student Grade Calculator")
    print("This program uses a list of dictionaries to manage student records.")
    records = load_records(FILE_NAME)

    while True:
        print("\nMenu")
        print("1. Add new student record")
        print("2. Display all student records")
        print("3. Class statistics")
        print("4. Search for student by name")
        print("5. Save records")
        print("6. Exit (type ESC or 6)")
        choice = input("Select an option: ").strip()

        if choice.upper() == "ESC" or choice == "6":
            save_records(records, FILE_NAME)
            print("Exiting program.")
            break
        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_students(records)
        elif choice == "3":
            class_statistics(records)
        elif choice == "4":
            search_student(records)
        elif choice == "5":
            save_records(records, FILE_NAME)
        else:
            print("Invalid selection. Please choose a number from 1 to 6 or type ESC.")


if __name__ == "__main__":
    main()
