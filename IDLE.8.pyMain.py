def miles_to_kilometers(miles):
    return miles * 1.609344

def pounds_to_kilograms(pounds):
    return pounds * 0.45359237

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


# Main program
miles = float(input("Enter distance in miles: "))
print("Distance in kilometers:", miles_to_kilometers(miles))

pounds = float(input("Enter weight in pounds: "))
print("Weight in kilograms:", pounds_to_kilograms(pounds))

fahrenheit = float(input("Enter temperature in Fahrenheit: "))
print("Temperature in Celsius:", fahrenheit_to_celsius(fahrenheit))
