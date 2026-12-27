
from datetime import datetime
import os

FILE_NAME = "diary.txt"


def read_entries():
    entries = []

    if not os.path.exists(FILE_NAME):
        return entries

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.rstrip("\n").split("|", 2)

                if len(parts) == 3:
                    entries.append({
                        "date": parts[0],
                        "time": parts[1],
                        "content": parts[2]
                    })

    except OSError:
        print("Error reading diary file.")

    return entries


def save_entries(entries):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for entry in entries:
                file.write(
                    f"{entry['date']}|{entry['time']}|"
                    f"{entry['content']}\n"
                )

    except OSError:
        print("Error saving diary file.")


def add_entry(entries):
    print("\nWrite your diary entry:")
    content = input("Your thoughts: ").strip()

    if not content:
        print("Diary entry cannot be empty.")
        return

    now = datetime.now()

    entry = {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "content": content.replace("|", "/")
    }

    entries.append(entry)
    save_entries(entries)

    print("Diary entry saved successfully!")


def view_entries(entries):
    if not entries:
        print("\nNo diary entries found.")
        return

    print("\n========== MY DIARY ==========")

    for number, entry in enumerate(entries, start=1):
        print(f"\nEntry {number}")
        print("Date:", entry["date"])
        print("Time:", entry["time"])
        print("Thoughts:", entry["content"])


def search_entries(entries):
    keyword = input("Enter keyword to search: ").strip()

    if not keyword:
        print("Please enter a keyword.")
        return

    found = False

    for number, entry in enumerate(entries, start=1):
        if keyword.casefold() in entry["content"].casefold():
            print(f"\nEntry {number}")
            print("Date:", entry["date"])
            print("Thoughts:", entry["content"])
            found = True

    if not found:
        print("No entries found with that keyword.")


def view_by_date(entries):
    date = input("Enter date (YYYY-MM-DD): ").strip()

    found = False

    for number, entry in enumerate(entries, start=1):
        if entry["date"] == date:
            print(f"\nEntry {number}")
            print("Time:", entry["time"])
            print("Thoughts:", entry["content"])
            found = True

    if not found:
        print("No entries found for this date.")


def edit_entry(entries):
    view_entries(entries)

    if not entries:
        return

    try:
        number = int(input("\nEnter entry number to edit: "))

        if number < 1 or number > len(entries):
            print("Invalid entry number.")
            return

        new_content = input("Enter updated thoughts: ").strip()

        if not new_content:
            print("Entry cannot be empty.")
            return

        entries[number - 1]["content"] = new_content.replace("|", "/")
        save_entries(entries)

        print("Diary entry updated successfully!")

    except ValueError:
        print("Please enter a valid number.")


def delete_entry(entries):
    view_entries(entries)

    if not entries:
        return

    try:
        number = int(input("\nEnter entry number to delete: "))

        if number < 1 or number > len(entries):
            print("Invalid entry number.")
            return

        del entries[number - 1]
        save_entries(entries)

        print("Diary entry deleted successfully!")

    except ValueError:
        print("Please enter a valid number.")


def show_dates(entries):
    if not entries:
        print("No diary dates available.")
        return

    dates = sorted(set(entry["date"] for entry in entries))

    print("\nDates with diary entries:")

    for date in dates:
        print(date)


def main():
    entries = read_entries()

    print("=" * 35)
    print("       WELCOME TO DIGITAL DIARY")
    print("=" * 35)

    if not os.path.exists(FILE_NAME):
        print("Welcome! Your new diary is ready.")

    while True:
        print("\n========== DIARY MENU ==========")
        print("1. Write New Entry")
        print("2. View All Entries")
        print("3. Search by Keyword")
        print("4. View Entries by Date")
        print("5. Edit Entry")
        print("6. Delete Entry")
        print("7. View All Entry Dates")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_entry(entries)

        elif choice == "2":
            view_entries(entries)

        elif choice == "3":
            search_entries(entries)

        elif choice == "4":
            view_by_date(entries)

        elif choice == "5":
            edit_entry(entries)

        elif choice == "6":
            delete_entry(entries)

        elif choice == "7":
            show_dates(entries)

        elif choice == "8":
            print("Your diary is safe. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-8.")


if __name__ == "__main__":
    main()
