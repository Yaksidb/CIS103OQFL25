CALORIES_PER_MINIUTE = 4.33
again = "y"
print("Calorie Table Program")
while again.lower() == "y":
    user_input = input("Enter running minutes: ").strip()
    if user_input == "":
        print("Minutes cannot be blank")
        again = input("Again y/n: ")
        continue
    minutes = int(user_input)
    if minutes <= 5:
        print("Minutes must be greater than 5")
        again = input("Again y/n: ")
        continue
    start = 5
    while start <= minutes:
        calories = start * CALORIES_PER_MINIUTE
        print(f"minutes: {start}  calories: {calories:.2f}")
        start += 5
    again = input("Again y/n: ")
print("----done")
    

