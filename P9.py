# FUNCTIONS
def acres_to_hectares(acres):
    return acres * 0.4047

def quarts_to_liters(quarts):
    return quarts * 0.946353

def fahrenheit_to_kelvin(f):
    return (f - 32) * (5/9) + 273.15

print("Conversion Program")

# LOOP
while True:
    print("------------")

    # ACRES
    try:
        acres = float(input("Enter acres: "))
        if acres < 0:
            print("Input error - acres")
        else:
            print(f"{acres} converts to {acres_to_hectares(acres)} hectares")
    except:
        print("Input error - acres")

    print("------------")

    # QUARTS
    try:
        quarts = float(input("Enter quarts: "))
        if quarts < 0:
            print("Input error - quarts")
        else:
            print(f"{quarts} converts to {quarts_to_liters(quarts)} liters")
    except:
        print("Input error - quarts")

    print("------------")

    # FAHRENHEIT
    try:
        f = float(input("Enter Fahrenheit: "))
        print(f"{f} converts to {fahrenheit_to_kelvin(f)} kelvin")
    except:
        print("Input error - Fahrenheit")

    print("------------")

    again = input("again y/n? ")
    if again.lower() != "y":
        print("========")
        print("--done")
        break
    else:
        print("========")
