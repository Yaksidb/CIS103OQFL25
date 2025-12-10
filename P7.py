def miles_to_kilometers(miles):
    return miles * 1.609344


def pounds_to_kilograms(pounds):
    return pounds * 0.45359237


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

m = float(input("Enter distance in miles: "))
km = miles_to_kilometers(m)
print("Distance in kilometers:", km)

lb = float(input("Enter weight in pounds: "))
kg = pounds_to_kilograms(lb)
print("Weight in kilograms:", kg)

f = float(input("Enter temperature in Fahrenheit: "))
c = fahrenheit_to_celsius(f)
print("Temperature in Celsius:", c)
