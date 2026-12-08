from main import show_menu
from delete_records import delete_records
5
def main():
    while True:
        show_menu()

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 6.")
            continue

        try:
            if choice == 1:
                add_record()
            elif choice == 2:
                display_records()
            elif choice == 3:
                search_by_id()
            elif choice == 4:
                update_record()
            elif choice == 5:
                delete_records()
            elif choice == 6:
                print("Goodbye!")
                break
            else:
                print("Invalid menu choice. Please enter a number between 1 and 6.")
        except UnicodeEncodeError:
            print("Could not read student.txt. The file must use UTF-8")
        except OSError as error:
            print("Could not read student.txt. The file must exist in the same directory as this program.")
        except ValueError as error:
            print(f"Invalid data in the files: {error}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram closed.")