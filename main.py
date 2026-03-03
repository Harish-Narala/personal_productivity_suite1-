from modules.calculator import Calculator
from modules.notes_manager import NotesManager
from modules.utils import print_header


def main():

    calculator = Calculator()
    notes = NotesManager()

    while True:
        print_header("PERSONAL PRODUCTIVITY SUITE")
        print("1. Calculator")
        print("2. Notes Manager")
        print("3. Exit")

        choice = input("Enter choice: ")

        # ---------------- CALCULATOR ----------------
        if choice == "1":

            print_header("CALCULATOR")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")

            operation = input("Choose operation: ")

            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers.")
                continue

            if operation == "1":
                print("Result:", calculator.add(a, b))
            elif operation == "2":
                print("Result:", calculator.subtract(a, b))
            elif operation == "3":
                print("Result:", calculator.multiply(a, b))
            elif operation == "4":
                print("Result:", calculator.divide(a, b))
            else:
                print("Invalid operation")

        # ---------------- NOTES MANAGER ----------------
        elif choice == "2":

            while True:
                print_header("NOTES MANAGER")
                print("1. Add Note")
                print("2. View Notes")
                print("3. Search Notes")
                print("4. Delete Note")
                print("5. Export to CSV")
                print("6. Backup Notes")
                print("7. Back to Main Menu")

                sub_choice = input("Choose option: ")

                if sub_choice == "1":
                    title = input("Enter title: ")
                    content = input("Enter content: ")
                    print(notes.add_note(title, content))

                elif sub_choice == "2":
                    all_notes = notes.view_notes()
                    if not all_notes:
                        print("No notes available.")
                    else:
                        for note in all_notes:
                            print("\n-------------------")
                            print("ID:", note["id"])
                            print("Title:", note["title"])
                            print("Content:", note["content"])

                elif sub_choice == "3":
                    keyword = input("Enter keyword: ")
                    results = notes.search_notes(keyword)
                    if not results:
                        print("No matching notes found.")
                    else:
                        for note in results:
                            print("\nID:", note["id"])
                            print("Title:", note["title"])
                            print("Content:", note["content"])

                elif sub_choice == "4":
                    try:
                        note_id = int(input("Enter note ID to delete: "))
                        print(notes.delete_note(note_id))
                    except ValueError:
                        print("Invalid ID!")

                elif sub_choice == "5":
                    print(notes.export_to_csv())

                elif sub_choice == "6":
                    print(notes.backup_notes())

                elif sub_choice == "7":
                    break

                else:
                    print("Invalid option")

        elif choice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()