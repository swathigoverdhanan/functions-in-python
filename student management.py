# Student Management System

students = []  # List to store student data

print("=== Student Management System ===")
print("Options: add | display | average | exit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Add new student
    if choice == "add":
        name = input("Enter student name: ").strip()
        if not name:
            print("Name cannot be empty!")
            continue
        try:
            score = float(input("Enter student score: "))
            if score < 0 or score > 100:
                print("Score must be between 0 and 100.")
                continue
            students.append({"name": name, "score": score})
            print(f"Student '{name}' added successfully!")
        except ValueError:
            print("Invalid input! Please enter a numeric score.")
            continue

    # Display all students
    elif choice == "display":
        if not students:
            print("No students added yet.")
            continue
        print("\n--- Student List ---")
        for i, s in enumerate(students, start=1):
            print(f"{i}. Name: {s['name']}, Score: {s['score']}")

    # Calculate average score
    elif choice == "average":
        if not students:
            print("No student data available.")
            continue
        avg = sum(s["score"] for s in students) / len(students)
        print(f"\nAverage Score of {len(students)} students: {avg:.2f}")

    # Exit program
    elif choice == "exit":
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid choice! Please enter add, display, average, or exit.")
