# Geraldine Whitaker
# This file is the main controller of the Grazioso Rescue Animal System. It manages user authentication,
# displays role-based menus, processes user input, and allows user to intake or reserve animals.

from Dog import Dog
from Monkey import Monkey
from Security import AuthSystem

ALLOWED_SPECIES = Monkey.ALLOWED_SPECIES

# Current list of dogs
dog_list = [
    Dog("Spot", "German Shepherd", "male", 1, 25.6, "05-12-2019", "United States", "intake", False, "United States"),
    Dog("Rex", "Great Dane", "male", 3, 35.2, "02-03-2020", "United States", "Phase I", False, "United States"),
    Dog("Bella", "Chihuahua", "female", 4, 25.6, "12-12-2019", "Canada", "in service", True, "Canada")
]

# Current list of monkeys
monkey_list = [
    Monkey("George", "Macaque", "male", 1, 25.6, "05-12-2022", "United States", "intake", False, "United States", 12.5, 20.4, 27.6),
    Monkey("Lola", "Tamarin", "female", 3, 25.6, "08-15-2020", "United States", "intake", False, "United States", 12.5, 20.4, 27.6),
    Monkey("Yoda", "Squirrel Monkey", "male", 4, 25.6, "02-06-2019", "Canada", "intake", False, "Canada", 12.5, 20.4, 27.6)
]


# Check that animal name is in either list
def animal_exists(name: str):
    return any(d.name.lower() == name.lower() for d in dog_list) or any(m.name.lower() == name.lower() for m in monkey_list)


# Check for valid input
def prompt_text(message: str):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Input cannot be empty. Try again.\n")


# Check that entered gender is either male or female
def prompt_gender():
    while True:
        gender = input("What is this animal's gender? (male/female): ").strip().lower()
        if gender in ("male", "female"):
            return gender
        print("Invalid gender. Enter 'male' or 'female'.\n")


# Check that entered value is an integer larger than 0
def prompt_int(message: str):
    while True:
        raw = input(message).strip()
        try:
            value = int(raw)
            if value < 0:
                print("Value cannot be negative.\n")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.\n")


# Check that entered value is a number larger than 0
def prompt_float(message: str):
    while True:
        raw = input(message).strip().replace(",", ".")
        try:
            value = float(raw)
            if value <= 0:
                print("Value must be greater than zero.\n")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.\n")


# Check for valid date and format
def prompt_date(message: str):
    while True:
        value = input(message).strip()
        parts = value.split("-")

        # Check for MM-DD-YYYY structure
        if len(parts) != 3:
            print("Invalid date format. Use MM-DD-YYYY.\n")
            continue

        mm, dd, yyyy = parts

        # Check for digits
        if not (mm.isdigit() and dd.isdigit() and yyyy.isdigit()):
            print("Invalid date format. Use numbers like 05-12-2019.\n")
            continue

        # Check year length
        if len(yyyy) != 4:
            print("Invalid year. Use 4 digits (YYYY).\n")
            continue

        # Validate date
        m = int(mm)
        d = int(dd)
        if not (1 <= m <= 12 and 1 <= d <= 31):
            print("Invalid month/day. Use a real date like 02-03-2020.\n")
            continue

        y = int(yyyy)
        if y < 1970:
            print("Year must be 1970 or later.\n")
            continue

        return value


def print_header():
    print("Name | Type | Training Status | In Service Country | Reserved")


def print_dogs():
    print_header()
    for d in dog_list:
        print(f"{d.name} | {d.breed} | {d.training_status} | {d.in_service_country} | {d.reserved}")


def print_monkeys():
    print_header()
    for m in monkey_list:
        print(f"{m.name} | {m.species} | {m.training_status} | {m.in_service_country} | {m.reserved}")


def print_available():
    print_header()
    for d in dog_list:
        if not d.reserved:
            print(f"{d.name} | {d.breed} | {d.training_status} | {d.in_service_country} | {d.reserved}")
    for m in monkey_list:
        if not m.reserved:
            print(f"{m.name} | {m.species} | {m.training_status} | {m.in_service_country} | {m.reserved}")


def intake_new_dog():
    print("\n--- Intake a New Dog (Admin) ---")

    name = prompt_text("What is the dog's name? ")
    if animal_exists(name):
        print("\nThis animal is already in our system.\n")
        return

    breed = prompt_text("What is the dog's breed? ")
    gender = prompt_gender()
    age = prompt_int("What is the dog's age? ")
    weight = prompt_float("What is the dog's weight? ")
    acquisition_date = prompt_date("What is the dog's acquisition date? (MM-DD-YYYY) ")
    acquisition_country = prompt_text("What is the dog's acquisition country? ")
    training_status = prompt_text("What is the dog's training status? (intake/Phase I/Phase II/Phase III/Phase IV/in service) ")
    in_service_country = prompt_text("What is the dog's in service country? ")

    try:
        dog = Dog(name, breed, gender, age, weight, acquisition_date, acquisition_country, training_status, False, in_service_country)
        dog_list.append(dog)
        print(f"\n{dog.name} has been added.\n")
    except ValueError as e:
        print(f"\nError: {e}\n")


def intake_new_monkey():
    print("\n--- Intake a New Monkey (Admin) ---")

    name = prompt_text("What is the monkey's name? ")
    if animal_exists(name):
        print("\nThis animal is already in our system.\n")
        return

    species = prompt_text("What is the monkey's species? ")
    if species not in ALLOWED_SPECIES:
        print("\nWe do not accept this species.\n")
        return

    gender = prompt_gender()
    age = prompt_int("What is the monkey's age? ")
    weight = prompt_float("What is the monkey's weight? ")
    acquisition_date = prompt_text("What is the monkey's acquisition date? (MM-DD-YYYY) ")
    acquisition_country = prompt_text("What is the monkey's acquisition country? ")
    training_status = prompt_text("What is the monkey's training status? (intake/Phase I/Phase II/Phase III/Phase IV/in service) ")
    in_service_country = prompt_text("What is the monkey's in service country? ")
    tail_length = prompt_float("What is the monkey's tail length? ")
    height = prompt_float("What is the monkey's height? ")
    body_length = prompt_float("What is the monkey's body length? ")

    try:
        monkey = Monkey(name, species, gender, age, weight, acquisition_date, acquisition_country, training_status, False,
                        in_service_country, tail_length, height, body_length)
        monkey_list.append(monkey)
        print(f"\n{monkey.name} has been added.\n")
    except ValueError as e:
        print(f"\nError: {e}\n")


def reserve_animal_customer():
    print("\n--- Reserve an Animal (Customer) ---")
    name = prompt_text("Enter the animal name you want to reserve: ")

    for d in dog_list:
        if d.name.lower() == name.lower():
            if d.reserved:
                print(f"\n{d.name} is already reserved.\n")
                return
            d.reserved = True
            print(f"\n{d.name} has been reserved.\n")
            return

    for m in monkey_list:
        if m.name.lower() == name.lower():
            if m.reserved:
                print(f"\n{m.name} is already reserved.\n")
                return
            m.reserved = True
            print(f"\n{m.name} has been reserved.\n")
            return

    print(f"\n{name} was not found. Please try again.\n")


def admin_menu():
    option = ""
    while option.lower() != "q":
        print("\nRescue Animal System Menu (ADMIN)")
        print("[1] Intake a new dog")
        print("[2] Intake a new monkey")
        print("[3] Print a list of all dogs")
        print("[4] Print a list of all monkeys")
        print("[5] Print a list of all animals that are not reserved")
        print("[q] Logout")

        option = input("Enter a menu selection: ").strip()

        if option == "1":
            intake_new_dog()
        elif option == "2":
            intake_new_monkey()
        elif option == "3":
            print_dogs()
        elif option == "4":
            print_monkeys()
        elif option == "5":
            print_available()
        elif option.lower() == "q":
            print("\nLogging out...\n")
        else:
            print("\nInvalid choice, try again.\n")


def customer_menu():
    option = ""
    while option.lower() != "q":
        print("\nRescue Animal System Menu (CUSTOMER)")
        print("[1] Print a list of all animals that are not reserved")
        print("[2] Reserve an animal")
        print("[q] Logout")

        option = input("Enter a menu selection: ").strip()

        if option == "1":
            print_available()
        elif option == "2":
            reserve_animal_customer()
        elif option.lower() == "q":
            print("\nLogging out...\n")
        else:
            print("\nInvalid choice, try again.\n")


def main():
    auth = AuthSystem()
    user = auth.login_prompt()
    if not user:
        return

    if user.role == "admin":
        admin_menu()
    else:
        customer_menu()

    print("Thanks for using Grazioso Salvare")


if __name__ == "__main__":
    main()
