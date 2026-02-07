"""
Instructions:
- Complete the detect_arrhythmia function to find abnormal heart rate readings
- Use a loop and conditional statements to filter readings
- Replace 'pass' with your code
- Test your function using: pytest test_detect_arrhythmia.py -v
"""


def detect_arrhythmia(heart_rates):
    """
    Assignment: Find Abnormal Heart Rates (Arrhythmia Detection)
    
    Task: Identify abnormal heart rate readings from a list of measurements.
    
    Abnormal Heart Rate Criteria:
    - Above 120 BPM (tachycardia)
    - Below 50 BPM (bradycardia)
    
    Requirements:
    - Use a loop to iterate through the heart_rates list
    - Use conditional statements to check if each rate is abnormal
    - Return a list containing all abnormal readings (above 120 or below 50)
    - Return an empty list if no abnormal readings are found
    
    Args:
        heart_rates (list): List of heart rate readings in beats per minute (BPM)
    
    Returns:
        list: List of abnormal heart rate values (above 120 or below 50 BPM)
    
    Examples:
        detect_arrhythmia([72, 125, 45, 80, 135]) -> [125, 45, 135]
        detect_arrhythmia([60, 70, 80, 90]) -> []
        detect_arrhythmia([130, 140, 150]) -> [130, 140, 150]
        detect_arrhythmia([30, 40, 45]) -> [30, 40, 45]
        detect_arrhythmia([]) -> []
    """
    # TODO: Implement arrhythmia detection using a loop and conditions
    
    pass  # Replace this with your code