
class Patient:

    def __init__(self,patient_id,name,age,gender,phone,disease):

        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.disease = disease

    
    def display_details(self):

        print("\n ______ Patient Details ______")

        print("patient ID \t:",self.patient_id,end='\n')
        print("patient Name \t:",self.name,end='\n')
        print("patient Age \t:",self.age,end='\n')
        print("patient Gender \t:",self.gender,end='\n')
        print("patient Phone \t:",self.phone,end='\n')
        print("patient Disease \t:",self.disease,end='\n')
