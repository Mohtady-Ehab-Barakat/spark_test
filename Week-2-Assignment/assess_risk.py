"""
Instructions:
- Complete the assess_risk function by implementing the risk classification logic
- Use if-elif-else statements to determine risk level
- Replace 'pass' with your code
- Test your function using: pytest test_assess_risk.py -v
"""


def assess_risk(age, bp, cholesterol):
    """
    Assignment: Assess Patient Cardiovascular Risk Level
    
    Task: Classify a patient's cardiovascular risk based on three factors:
    - age: Patient's age in years
    - bp: Blood pressure (systolic) in mmHg
    - cholesterol: Total cholesterol in mg/dL
    
    MODERATE RISK if:
    - age > 45 AND (bp > 130 OR cholesterol > 200)
    - bp > 140 OR cholesterol > 240
    
    LOW RISK:
    - All other cases
    
    Args:
        age (int): Patient's age in years
        bp (int): Blood pressure (systolic) in mmHg
        cholesterol (int): Total cholesterol in mg/dL
    
    Returns:
        str: Risk classification - "High Risk", "Moderate Risk", or "Low Risk"
    
    Examples:
        assess_risk(65, 150, 250) -> "High Risk"
        assess_risk(50, 145, 210) -> "Moderate Risk"
        assess_risk(30, 120, 180) -> "Low Risk"
    """
    # TODO: Implement risk classification logic using if-elif-else statements
    
    pass  # Replace this with your code