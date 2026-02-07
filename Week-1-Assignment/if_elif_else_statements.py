def scan_type_classification():
    """
    Assignment: Scan Type Classification
    
    Given: modality = "MRI"
    
    Task: Write an if-elif-else statement that returns:
    - "Magnetic Resonance Imaging" for "MRI"
    - "Computed Tomography" for "CT"
    - "Other imaging modality" otherwise
    
    Returns:
        str: The classification of the imaging modality
    """
    modality = "MRI"
    
    # TODO: Write your if-elif-else statement here
    
    return None


def patient_risk_level():
    """
    Assignment: Patient Risk Level Classification
    
    Given: age = 65
    
    Task: Classify the patient's risk level:
    - "High risk" if age > 60
    - "Moderate risk" if 40 ≤ age ≤ 60
    - "Low risk" otherwise
    
    Returns:
        str: The patient risk classification
    """
    age = 65
    
    # TODO: Write your if-elif-else statement here
    
    return None


def image_resolution_classification():
    """
    Assignment: Image Resolution Classification
    
    Given: resolution = "512x512"
    
    Task: Write an if-elif-else statement that classifies resolution as:
    - "Low Resolution" if width < 512
    - "Medium Resolution" for 512 ≤ width ≤ 1024
    - "High Resolution" otherwise
    
    Hint: You'll need to extract the width from the resolution string
    
    Returns:
        str: The resolution classification
    """
    resolution = "512x512"
    
    # TODO: Extract width from resolution string
    # TODO: Write your if-elif-else statement here
    
    return None


def determine_contrast_type():
    """
    Assignment: Determine Contrast Type for MRI
    
    Given: patient_age = 35
    
    Task: Determine contrast type based on age:
    - "Pediatric contrast" if patient_age < 10
    - "Standard contrast" if 10 ≤ patient_age < 60
    - "Low-dose contrast" otherwise
    
    Returns:
        str: The contrast type
    """
    patient_age = 35
    
    # TODO: Write your if-elif-else statement here
    
    return None


def scan_time_warning():
    """
    Assignment: Scan Time Warning
    
    Given: scan_time = 15 (in minutes)
    
    Task: Classify the scan time:
    - "Fast scan" if time < 10
    - "Optimal scan" if 10 ≤ time ≤ 20
    - "Long scan, check settings" otherwise
    
    Returns:
        str: The scan time classification
    """
    scan_time = 15
    
    # TODO: Write your if-elif-else statement here
    
    return None


def detect_motion_artifacts():
    """
    Assignment: Detect Motion Artifacts
    
    Given: motion_level = 2 (ranging from 1 to 5)
    
    Task: Classify motion artifacts:
    - "Minimal artifact" if motion_level == 1
    - "Moderate artifact" if 2 ≤ motion_level ≤ 3
    - "Severe artifact, re-scan required" otherwise
    
    Returns:
        str: The motion artifact classification
    """
    motion_level = 2
    
    # TODO: Write your if-elif-else statement here
    
    return None
