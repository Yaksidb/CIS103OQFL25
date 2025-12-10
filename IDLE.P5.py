choice = input("Enter A for add, S for subtract, M for multiply, D for divide: ").upper()
num = float(input("Enter a number for the table: "))
for i in range(1, 11):
    if choice == "A":
        result = num +1
        print(f"{result} = {num} + {i}")
    elif choice == "S":
        result = num -1
        print(f"{result} = {num} - {i}")
    elif choice == "M":
        result = num *1
        print(f"{result} = {num} * {i}")
    elif choice == "D":
        result = num /1
        print(f"{result} = {num} / {i}")
    else:
        print("Invalid choice")



