print("Did you have a Medical Cause?")
medical_cause = input("[Y/N]")

if medical_cause == 'Y' or medical_cause == 'y':
    print("You are allowed to attend Exam")
elif medical_cause == 'N' or medical_cause == 'n':
    atten = int(input("Enter the Attendence on the Student: "))
    if atten >= 75:
        print("Allowed")
    else:
        print("Not Allowed")
else:
    print("Enter Proper Input Next.")