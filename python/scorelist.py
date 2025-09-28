def main():
    studentgrades = {}
    while True:
        choice = input("Enter '1 to add a student, '2' to update the score, or '3' to print all students: ").strip()
        if choice == '1':
            name = input("Enter student name: ").strip()
            score = int(input("Enter student score: ").strip())
            studentgrades[name] = score
        elif choice == '2':
            name = input("Enter student name to update: ").strip()
            if name in studentgrades:
                new_score = int(input("Enter new score: ").strip())
                studentgrades[name] = new_score
            else:
                print("Student not found.")
        elif choice == '3':
            for name, score in studentgrades.items():
                print(f"{name}: {score}")
        else:
            print("Invalid choice. Please try again.")
            break
if __name__ == "__main__":
    main()
