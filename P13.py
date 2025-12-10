# CIS103 – Decimal to Roman Numeral Dictionary Program

def run_program():

    # Starting dictionary from the table
    roman_dict = {
        1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI",
        7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII",
        13: "XIII", 14: "XIV", 15: "XV", 16: "XVI", 17: "XVII", 18: "XVIII",
        19: "XIX", 20: "XX", 21: "XXI", 22: "XXII", 23: "XXIII", 24: "XXIV"
    }

    while True:
        print("\nEnter a decimal number (0 or negative to quit):")

        # ----------------- Validate input -----------------
        user_input = input("Number: ").strip()

        if user_input == "":
            print("Error: input cannot be blank.")
            continue

        try:
            number = int(user_input)
        except:
            print("Error: input must be an integer.")
            continue

        # Exit condition
        if number <= 0:
            print("\nExiting loop...\n")
            break

        # ----------------- Lookup dictionary -----------------
        if number in roman_dict:
            print(f"Roman numeral for {number} is {roman_dict[number]}")
        else:
            print("Number not found in dictionary.")
            add_choice = input("Do you want to add it? (y/n): ").lower()

            if add_choice == "y":
                roman = input("Enter Roman numeral: ").strip().upper()

                # Roman numeral must be alphabetic
                if not roman.isalpha():
                    print("Error: Roman numeral must be alphabetic letters only.")
                else:
                    roman_dict[number] = roman
                    print(f"Added {number}: {roman} to dictionary.")
            else:
                print("Value not added.")

    # ----------------- Print final dictionary -----------------
    print("Final Dictionary:")
    for key in sorted(roman_dict):
        print(key, ":", roman_dict[key])
    print()


# ----------------- MAIN LOOP -----------------
while True:
    run_program()

    again = input("Run the program again? (y/n): ").lower()
    if again != "y":
        print("Program ended.")
        break
