units = int(input("Enter the number of units you have consumed"))
if (units < 50):
    amount = units*2.25
    surcharge = 25
elif (units <= 100):
    amount = (50*2.25) + ((units - 50)*3.5)
    surcharge = 50
elif (units<=200):
    amount = (50*2.25)+(50*3.5)+((units - 100)*4.75)
    surcharge = 75
else:
    amount = (50*2.25)+(50*3.5)+(100*4.75)+((units - 200))
total = amount + surcharge
print("\n Electricity bill = %.2f"%total)