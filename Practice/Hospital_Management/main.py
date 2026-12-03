from hospital import Hospital
from patient import Patient

hospital = Hospital()
id = 100

while True:

    print("\n\tHospital Management System")

    print("1--> Add patients")
    print("2--> View All patients")
    print("3--> Exit our Program")

    choice = input("\nEnter your Choice\t:")

    if choice =='1':
        
        name = input("Enter patient Name \t:")
        age = input("Enter Patint age \t:")
        gender = input("Enter Gender \t:")
        phone = input("Enter Phone \t:")
        disease = input("Enter Disease \t:")

        patient = Patient(id,name,age,gender,phone,disease)
        id+=1

        hospital.add_patient(patient)

    elif choice =='2':
        hospital.show_patients()
    elif choice =='3':
        print("\tThank You!")
        break
    else:
        print("\t Invalid Input : try again")

