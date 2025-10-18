MedicalCause = input("Do you have a medical cause, Y or N: ")
atten = int(input("How much is your class attendence: "))
if MedicalCause == "Y":
    print("You are allowed")
else:
    if atten>=75:
        print("Allowed")
    else:
        print("Not Allowed")