PoundsPurchased = float(input("enter number of pounds purchase:"))
Price = 0.99
GrossSales = Price*PoundsPurchased
print(GrossSales)
if PoundsPurchased >=10 and PoundsPurchased <= 99.99:
    DiscountAmount = GrossSales*0.1
elif PoundsPurchased >=100 and PoundsPurchased <= 999.99:
    DiscountAmount = GrossSales*0.2
elif PoundsPurchased >=1000 and PoundsPurchased <= 9999.99:
    DiscountAmount = GrossSales*0.3
elif PoundsPurchased >=10000:
    DiscountAmount = GrossSales*0.4
print("Number of Pounds: " + str(PoundsPurchased))
print("GrossSales: " + str(GrossSales))
print("Discount: " + str(DiscountAmount))
print("Final Amount: " + str(GrossSales*DiscountAmount))
