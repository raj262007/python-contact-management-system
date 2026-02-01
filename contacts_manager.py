import json
import re
import csv
from datetime import datetime, timedelta

DATA_FILE = "contacts_data.json"

# ------------------ UTILITIES ------------------ #

def print_header(title):
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)

def print_menu():
    print("""
==============================
          MAIN MENU
==============================
1. Add New Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Exit
==============================""")

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def now():
    return datetime.now().isoformat()

# ------------------ FILE HANDLING ------------------ #

def load_contacts():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("\n✅ No existing contacts file found. Starting fresh.")
        return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print("✅ Contacts saved to contacts_data.json")

# ------------------ CORE FEATURES ------------------ #

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter contact name: ").strip()
    if name in contacts:
        print("❌ Contact already exists")
        return

    while True:
        phone_input = input("Enter phone number: ")
        valid, phone = validate_phone(phone_input)
        if valid:
            break
        print("❌ Invalid phone number")

    email = input("Enter email (optional, press Enter to skip): ").strip()
    if email and not validate_email(email):
        print("❌ Invalid email format")
        email = ""

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group,
        "created_at": now(),
        "updated_at": now()
    }

    print(f"✅ Contact '{name}' added successfully!")
    save_contacts(contacts)

def view_all_contacts(contacts):
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)

    if not contacts:
        print("No contacts available.")
        return

    for name, info in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info["email"]:
            print(f"   📧 {info['email']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)

def search_contact(contacts):
    key = input("Enter name to search: ").lower()
    results = {k: v for k, v in contacts.items() if key in k.lower()}

    if not results:
        print("No contacts found.")
        return

    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)
    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   📞 Phone: {info['phone']}")
        if info["email"]:
            print(f"   📧 Email: {info['email']}")
        if info["address"]:
            print(f"   📍 Address: {info['address']}")
        print(f"   👥 Group: {info['group']}")

def update_contact(contacts):
    name = input("Enter contact name to update: ")
    if name not in contacts:
        print("❌ Contact not found")
        return

    phone = input("New phone (Enter to skip): ")
    if phone:
        valid, cleaned = validate_phone(phone)
        if valid:
            contacts[name]["phone"] = cleaned

    email = input("New email (Enter to skip): ")
    if email and validate_email(email):
        contacts[name]["email"] = email

    contacts[name]["updated_at"] = now()
    print("✅ Contact updated")
    save_contacts(contacts)

def delete_contact(contacts):
    name = input("Enter contact name to delete: ")
    if name in contacts:
        del contacts[name]
        print("🗑 Contact deleted")
        save_contacts(contacts)
    else:
        print("❌ Contact not found")

def export_to_csv(contacts):
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Group"])
        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"], info["group"]])
    print("✅ Contacts exported to contacts.csv")

def view_statistics(contacts):
    print("\n--- CONTACT STATISTICS ---")
    print(f"Total Contacts: {len(contacts)}\n")

    groups = {}
    recent = 0
    week_ago = datetime.now() - timedelta(days=7)

    for info in contacts.values():
        groups[info["group"]] = groups.get(info["group"], 0) + 1
        if datetime.fromisoformat(info["updated_at"]) >= week_ago:
            recent += 1

    print("Contacts by Group:")
    for g, c in groups.items():
        print(f"  {g}: {c} contact(s)")

    print(f"\nRecently Updated (last 7 days): {recent}")

# ------------------ MAIN PROGRAM ------------------ #

def main():
    print_header("CONTACT MANAGEMENT SYSTEM")
    contacts = load_contacts()

    while True:
        print_menu()
        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            view_all_contacts(contacts)
        elif choice == "6":
            export_to_csv(contacts)
        elif choice == "7":
            view_statistics(contacts)
        elif choice == "8":
            save_contacts(contacts)
            print_header("Thank you for using Contact Management System!")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
