import random

# FUNCTIONS FOR EACH LOTTERY GAME

def powerball():
    numbers = random.sample(range(1, 70), 5)   # 5 numbers from 1–69
    numbers.sort()
    print("\nPowerball:", numbers)

def mega_million():
    numbers = random.sample(range(1, 71), 5)   # 5 numbers from 1–70
    numbers.sort()
    print("\nMega Million:", numbers)

def lucky_day_lotto():
    numbers = random.sample(range(1, 46), 5)   # 5 numbers from 1–45
    numbers.sort()
    print("\nLucky Day Lotto:", numbers)

def lotto():
    numbers = random.sample(range(1, 53), 6)   # 6 numbers from 1–52
    numbers.sort()
    print("\nLotto:", numbers)


def main():
    while True:
        print("\n- Illinois Lottery Generator -")
        print("1. Powerball")
        print("2. Mega Million")
        print("3. Lucky Day Lotto")
        print("4. Lotto")
        print("9. Quit")

        choice = input("Enter your selection: ")

        if choice == "1":
            powerball()
        elif choice == "2":
            mega_million()
        elif choice == "3":
            lucky_day_lotto()
        elif choice == "4":
            lotto()
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("\n ERROR: Invalid menu selection ")

        input("\nPress Enter to return to menu...")

# Run the program
main()
