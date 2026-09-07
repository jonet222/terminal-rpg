import os


# =========================
# Setup
# =========================

os.chdir("Data")


def clear():
    os.system("clear")


# =========================
# Player
# =========================

current_weapon = None
current_helmet = None


valid_weapons = [
    "",
    "Wooden Sword",
    "Stone Sword",
    "Iron Sword",
    "Lollipop"
]


weapon_damage = {
    "Lollipop": 2,
    "Wooden Sword": 20,
    "Stone Sword": 35,
    "Iron Sword": 60
}


# =========================
# Inventory
# =========================

def update_inventory():
    global current_weapon
    global current_helmet

    try:
        with open("inventory.txt", "r") as file:
            lines = file.readlines()

        # Weapon
        if len(lines) >= 1:
            weapon = lines[0].strip()

            if weapon in valid_weapons:
                current_weapon = weapon
            else:
                current_weapon = None

        # Helmet
        if len(lines) >= 2:
            current_helmet = lines[1].strip()

    except FileNotFoundError:
        print("ERROR: inventory.txt was not found!")
        current_weapon = None
        current_helmet = None


def inventory():
    update_inventory()
    clear()

    print("\033[38;5;21m _____                 _               \033[0m")
    print("\033[38;5;21m|     |___ _ _ ___ ___| |_ ___ ___ _ _ \033[0m")
    print("\033[38;5;21m|-   -|   | | | -_|   |  _| . |  _| | |\033[0m")
    print("\033[38;5;21m|_____|_|_|\_/|___|_|_|_| |___|_| |_  |\033[0m")
    print("\033[38;5;21m                                  |___|\033[0m")
    print()

    # Weapon
    if current_weapon in ("", None):
        print("You have no weapons!")
    else:
        damage = weapon_damage.get(current_weapon, 0)
        print(f"Current weapon: {current_weapon} (Damage: {damage})")

    print()

    # Helmet
    if current_helmet in ("", None):
        print("You have no helmet!")
    else:
        print(f"Current helmet: {current_helmet}")

    input("\nPress enter to continue...")


# =========================
# Computer
# =========================

def computer_nums():
    print("\033[38;5;46m[01] [02] [03] [04] [05]\033[0m")
    print("\033[38;5;46m[11] [12] [13] [14] [15]\033[0m")
    print("\033[38;5;46m[21] [22] [23] [24] [25]\033[0m")
    print("\033[38;5;46m[31] [32] [33] [34] [35]\033[0m")
    print("\033[38;5;46m[41] [42] [43] [44] [45]\033[0m")
    print("\033[38;5;46m[51] [52] [53] [54] [55]\033[0m")


def computer():
    clear()

    print("You turn on your computer and see these folders:")
    print()

    computer_nums()

    print()
    print("Which folder do you open?")

    user_input = input(">> ")

    if user_input == "[34]":
        clear()
        print("WORK IN PROGRESS")
        input("\nPress enter to continue...")
    else:
        print("The folder was empty.")
        input("Press enter to continue...")


# =========================
# Rooms
# =========================

def wake_up():
    while True:
        update_inventory()
        clear()

        print("You just woke up from a long nap.")
        print("You're in your bedroom. It's morning.")
        print()
        print("What do you do?")
        print()
        print("1. Check inventory")
        print("2. Check computer")
        print("3. Go to your kitchen")
        print("4. Quit")

        user_input = input("\n>> ")

        if user_input == "1" or user_input.lower() == "check inventory":
            inventory()

        elif user_input == "2" or user_input.lower() == "check computer":
            computer()

        elif user_input == "3" or user_input.lower() == "go to your kitchen":
            kitchen()

        elif user_input == "4":
            print("Goodbye!")
            break


def kitchen():
    while True:
        update_inventory()
        clear()

        print("You walked to your kitchen, taking in the sight of your familiar routine.")
        print()
        print("What do you do?")
        print()
        print("1. Go back to your bedroom")
        print("2. Check inventory")
        print("3. Leave the house")

        user_input = input("\n>> ")

        if user_input == "1" or user_input.lower() == "go back to your bedroom":
            return

        elif user_input == "2" or user_input.lower() == "check inventory":
            inventory()

        elif user_input == "3" or user_input.lower() == "leave the house":
            left_house()


def left_house():
    while True:
        update_inventory()
        clear()

        print("You left your home, stepping into the (dangerous) streets of Rio de Janeiro.")
        print()
        print("What do you do?")
        print()
        print("1. Walk to the local trust-worthy market")
        print("2. Go back home")

        user_input = input("\n>> ")

        if user_input == "1" or user_input.lower() == "walk to the local trust-worthy market":
            return

        elif user_input == "2" or user_input.lower() == "go back home":
            inventory()


# =========================
# Main Menu
# =========================

def main_menu():
    update_inventory()
    clear()

    print("\033[38;5;21m _____             \033[0m")
    print("\033[38;5;21m|     |___ ___ _ _ \033[0m")
    print("\033[38;5;21m| | | | -_|   | | |\033[0m")
    print("\033[38;5;21m|_|_|_|___|_|_|___|\033[0m")
    print()

    print("Welcome to Brazilian RPG!")
    print("A Brazil-themed RPG game played entirely in the terminal!")
    print()
    print("If you're new, just press Enter.")
    print("If you've already played, type in your save code.")

    user_input = input("\n>> ")

    if user_input == "":
        wake_up()
    else:
        print("Save system coming soon!")
        input("\nPress enter to continue...")
        wake_up()


# =========================
# Start Game
# =========================

main_menu()
