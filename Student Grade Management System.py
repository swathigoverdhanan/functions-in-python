from functools import reduce

# --- Function 1: Calculate average marks using *args ---
def calculate_average(*args):
    return sum(args) / len(args) if args else 0


# --- Function 2: Convert marks to grades using map() + lambda ---
def marks_to_grades(marks):
    return list(map(lambda m: "A" if m >= 90 else "B" if m >= 80 else "C" if m >= 70 else "F", marks))


# --- Function 3: Filter passed students (grade not 'F') ---
def filter_passed_students(students):
    return list(filter(lambda s: s["grade"] != "F", students))


# --- Function 4: Find highest score using reduce() ---
def find_highest_score(students):
    return reduce(lambda a, b: a if a > b else b, [s["average"] for s in students])


# --- Function 5: Recursive display of first n students ---
def display_students_recursive(students, n, index=0):
    if index == n or index >= len(students):
        return
    s = students[index]
    print(f"Name: {s['name']}, Age: {s['age']}, Avg: {s['average']:.2f}, Grade: {s['grade']}")
    display_students_recursive(students, n, index + 1)


# --- Function 6: Create student using **kwargs ---
def create_student(**kwargs):
    return kwargs


# --- Program Execution ---
if __name__ == "__main__":
    print("=== Student Grade Management System ===\n")

    # Create sample students dynamically
    student1 = create_student(name="Riya", age=16)
    student2 = create_student(name="Arjun", age=17)
    student3 = create_student(name="Meera", age=16)

    # Each student’s marks (for example)
    marks_list = {
        "Riya": [85, 90, 88],
        "Arjun": [72, 68, 75],
        "Meera": [95, 92, 98]
    }

    students = []

    # Calculate average and grade for each student
    for s in [student1, student2, student3]:
        name = s["name"]
        avg = calculate_average(*marks_list[name])
        grade = marks_to_grades([avg])[0]
        s["average"] = avg
        s["grade"] = grade
        students.append(s)

    # Display all students
    print("\n--- All Students ---")
    for s in students:
        print(f"Name: {s['name']}, Age: {s['age']}, Avg: {s['average']:.2f}, Grade: {s['grade']}")

    # Filter passed students
    passed = filter_passed_students(students)
    print("\n--- Passed Students ---")
    for s in passed:
        print(f"{s['name']} ({s['grade']})")

    # Find highest score using reduce()
    highest = find_highest_score(students)
    print(f"\nHighest Average Score: {highest:.2f}")

    # Recursively print first n students
    print("\n--- Displaying First 2 Students (Recursion) ---")
    display_students_recursive(students, 2)
