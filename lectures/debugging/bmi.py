"""
Calculate BMI based on height and weight for a list of patients.

Can you find all of the bugs in this code? If you see the bug right away,
you should STILL do the debugging to demonstrate the bug and practice
debugging.
    - Using print statement debugging?
    - Using the debugger?
"""

def calculate_bmi(weight, height):
    return weight / (height ** 2)

def calculate_bmi_for_list(patients):
    for patient in patients:
        weight, height = patients[0]
        bmi = calculate_bmi(height, weight)
        print("Patient's BMI is:", bmi)

if __name__ == '__main__':
    patients = [[70, 1.8], [80, 1.9], [150, 1.7]]
    calculate_bmi_for_list(patients)
