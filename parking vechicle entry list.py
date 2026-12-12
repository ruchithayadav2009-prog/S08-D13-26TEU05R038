import os
from datetime import datetime

FILE = "parking.txt"
PAGE_SIZE = 10
TOTAL_SLOTS = 50

def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return [line.strip().split("|") for line in f if line.strip()]

def save_data(data):
    with open(FILE, "w") as f:
        for record in data:
            f.write("|".join(record) + "\n")

def add_vehicle():
    data = load_data()

    if len(data) >= TOTAL_SLOTS:
        print("Parking is full!")
        return

    vehicle = input("Vehicle number: ").upper()
    vtype = input("Vehicle type (car/bike): ").lower()

    if vtype not in ["car", "bike"]:
        print("Invalid vehicle type!")
        return

    entry = datetime.now().strftime("%Y-%m-%d %H:%M")
    data.append([vehicle, vtype, entry, "Not Exited", "0"])

    save_data(data)
    print("Vehicle entry saved successfully!")

def exit_vehicle():
    data = load_data()
    vehicle = input("Enter vehicle number: ").upper()

    for record in data:
        if record[0] == vehicle and record[3] == "Not Exited":
            entry_time = datetime.strptime(
                record[2], "%Y-%m-%d %H:%M"
            )
            exit_time = datetime.now()

            hours = max(1, (exit_time - entry_time).seconds // 3600)
            hours += 1 if (exit_time - entry_time).seconds % 3600 else 0

            rate = 30 if record[1] == "car" else 15
            fee = hours * rate

            record[3] = exit_time.strftime("%Y-%m-%d %H:%M")
            record[4] = str(fee)

            save_data(data)
            print("Exit recorded successfully!")
            print("Parking Fee: Rs.", fee)
            return

    print("Active vehicle not found!")

def show_page(page):
    data = load_data()
    total_pages = max(1, (len(data) + PAGE_SIZE - 1) // PAGE_SIZE)

    if page < 1 or page > total_pages:
        print("Invalid page number!")
        return

    start = (page - 1) * PAGE_SIZE
    records = data[start:start + PAGE_SIZE]

    print("\n--- PARKING VEHICLE ENTRY LIST ---")
    print("Page", page, "of", total_pages)
    print("-" * 75)
    print("Vehicle | Type | Entry Time | Exit Time | Fee")
    print("-" * 75)

    for r in records:
        print(" | ".join(r))

    print("-" * 75)

def view_records():
    page = 1

    while True:
        show_page(page)
        print("\n1. Next Page")
        print("2. Previous Page")
        print("3. Jump to Page")
        print("4. Back to Menu")

        choice = input("Enter choice: ")

        data = load_data()
        total_pages = max(1, (len(data) + PAGE_SIZE - 1) // PAGE_SIZE)

        if choice == "1":
            if page < total_pages:
                page += 1
            else:
                print("Last page reached!")

        elif choice == "2":
            if page > 1:
                page -= 1
            else:
                print("First page reached!")

        elif choice == "3":
            try:
                new_page = int(input("Enter page number: "))
                if 1 <= new_page <= total_pages:
                    page = new_page
                else:
                    print("Pages cannot go below 1 or past the last page.")
            except ValueError:
                print("Enter a valid number!")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

def main():
    while True:
        print("\n=== PARKING VEHICLE ENTRY LIST ===")
        print("1. Vehicle Entry")
        print("2. Vehicle Exit and Fee")
        print("3. View Records Page by Page")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_vehicle()
            elif choice == 2:
                exit_vehicle()
            elif choice == 3:
                view_records()
            elif choice == 4:
                print("Thank you!")
                break
            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")

main()