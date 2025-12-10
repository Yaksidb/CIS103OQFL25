# CIS103 – Rainfall Program (2017)

# Month list CAN be hard-coded (teacher allows this)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

rainfall = []   # This list must be FILLED BY INPUT – cannot be hard-coded

print("Enter the rainfall amounts for each month in 2017:")
print("Values must be numeric, not negative, and not blank.\n")

# Input loop with validation
for month in months:
    valid = False
    while not valid:
        value = input(f"{month}: ")

        if value.strip() == "":
            print("Error: value cannot be blank.")
            continue

        try:
            number = float(value)
        except ValueError:
            print("Error: rainfall must be a number.")
            continue

        if number < 0:
            print("Error: rainfall cannot be negative.")
            continue

        # Passed all validation
        rainfall.append(number)
        valid = True

# Calculations
highest = max(rainfall)
lowest = min(rainfall)
total = sum(rainfall)
average = total / len(rainfall)

# Find the months for highest and lowest values
high_month = months[rainfall.index(highest)]
low_month = months[rainfall.index(lowest)]

# Output results
print("\nData list:", rainfall)
print(f"Highest: {high_month}  {highest}")
print(f"Lowest:  {low_month}  {lowest}")
print(f"Total:   {total}")
print(f"Average: {round(average, 2)}")
