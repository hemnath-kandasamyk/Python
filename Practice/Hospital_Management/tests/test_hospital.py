from patient import Patient
from hospital import Hospital

def test_patient_creation():

    patient = Patient(
        100,
        "Parthiban",
        41,
        "Male",
        '6379470016',
        "Myophia"
    )

    assert patient.name == 'Parthiban'
    assert patient.age == 41
    assert patient.patient_id == 100

def test_add_patient():

    hospital = Hospital()
    patient = Patient(
        100,
        "Parthiban",
        41,
        "Male",
        '6379470016',
        "Myophia"
    )

    hospital.add_patient(patient)

    assert len(hospital.patients) ==1