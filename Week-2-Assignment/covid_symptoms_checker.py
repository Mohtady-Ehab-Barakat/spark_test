"""
Instructions:
- Complete the covid_symptoms_checker function to detect potential COVID-19 cases
- Check if the patient has at least two COVID symptoms from the list
- Replace 'pass' with your code
- Test your function using: pytest test_covid_symptoms_checker.py -v
"""


def covid_symptoms_checker(symptoms):
    """
    Assignment: Detect COVID-19 Symptoms
    
    Task: Check if a patient has at least two of the following COVID-19 symptoms:
    - "fever"
    - "cough"
    - "fatigue"
    - "loss of taste"
    - "difficulty breathing"
    
    Requirements:
    - Count how many of the above symptoms are present in the symptoms list
    - Return "Likely COVID" if 2 or more symptoms are present
    - Return "Unlikely COVID" if fewer than 2 symptoms are present
    
    Args:
        symptoms (list): List of symptom strings reported by the patient
    
    Returns:
        str: "Likely COVID" or "Unlikely COVID"
    
    Examples:
        covid_symptoms_checker(["fever", "cough"]) -> "Likely COVID"
        covid_symptoms_checker(["fever", "cough", "fatigue"]) -> "Likely COVID"
        covid_symptoms_checker(["fever"]) -> "Unlikely COVID"
        covid_symptoms_checker(["headache", "fever"]) -> "Unlikely COVID"
        covid_symptoms_checker([]) -> "Unlikely COVID"
    """
    # TODO: Implement COVID symptoms checking logic
    
    pass  # Replace this with your code