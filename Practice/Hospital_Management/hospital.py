from patient import Patient

class Hospital:

    def __init__(self):

        self.patients = []
    
    def add_patient(self,patient):

        self.patients.append(patient)
        print("\nPtient added successful!")

    def show_patients(self):

        if not self.patients:
            print("\n No Patient's Registered.")
        else :

            for patient in self.patients:
                patient.display_details()
    
