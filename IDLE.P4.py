Name = input("Enter Name:")
if len(Name)== 0:
    print("Name cannot be blank")
elif len(Name)< 3:
    print("Name too short")
elif not Name.replace(" ", "").isalpha():
    print("Name must be alphabetic")
else:
    print("Name:", Name, "valid")
AccountNumber = input("Enter Account Number:")
if len(AccountNumber)== 0 or AccountNumber.isspace():
    print("Account number cannot be blank")
elif not AccountNumber.isdigit():
    print("Account number must be numeric")
elif len(AccountNumber)!= 9:
    print("Account number must be 9 Digits")
else:
    print("Account Number:", AccountNumber, "valid")
PaymentAmount = input("Enter Payment Amount:")
if len(PaymentAmount)== 0 or PaymentAmount.isspace():
    print("Payment cannot be blank")
    
elif not PaymentAmount.replace(".", "", 1).isdigit():
    print("Payment must be numeric")
else:
    value = float(PaymentAmount)
    if value == 0:
            print("Payment cannot be zero")
    elif value < 0:
            print("Payment cannot be negative")
    else:
        print("Payment Amount:", value, "valid")
print("\n--- Final Results ---")
print("Name: ", Name)
print("Account Number: ", AccountNumber)
print("Payment Amount: ", PaymentAmount)
                           
