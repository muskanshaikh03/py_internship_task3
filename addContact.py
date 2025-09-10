# Function to add a new contact
def add_contact(name, phone):
    # Check phone number must be exactly 10 digits
    if len(phone) != 10 or not phone.isdigit():
        print("Phone number must be 10 digits.")
        return
    try:
        with open("contacts.txt", "a") as file:
            file.write(f"{name},{phone}\n")
        print("Contact saved!")
    except:
        print("Error while saving contact.")

# Function to view all contacts
def view_contacts():
    try:
        with open("contacts.txt", "r") as file:
            for line in file:
                name, phone = line.strip().split(",")
                print(f"Name: {name}, Phone: {phone}")
    except FileNotFoundError:
        print("No contacts found. Add one first.")
    except:
        print("Error while reading contacts.")

# Main menu loop
while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone (10 digits): ")
        add_contact(name, phone)
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
