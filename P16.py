def recursive_sum(n):
    """Return the sum from n down to 1 using recursion."""
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)


def build_addition_string(n):
    """Create the addition string: 5+4+3+2+1"""
    if n == 1:
        return "1"
    return str(n) + "+" + build_addition_string(n - 1)


print("sum up numbers")

while True:
    user_input = input("enter number:")

    # Input validation
    if user_input.strip() == "":
        print("Invalid input detected")
        continue

    # Check if number
    try:
        number = int(user_input)
    except ValueError:
        print("Invalid input detected")
        continue

    # Check negative
    if number < 0:
        print("number cannot be negative")
        continue

    # Compute and display result
    addition_string = build_addition_string(number)
    total = recursive_sum(number)
    print(f"{addition_string} = {total}")

    # Ask to continue
    again = input("Another number (y/n): ").lower()
    if again != "y":
        break

print("--done--")
