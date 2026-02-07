"""
Medical Imaging Programming Assignment: If-Else Statements

Instructions:
- Complete each function by writing the required if-elif-else or if-else statements
- Replace the TODO comments with your code
- Test your functions using the test section at the bottom
- Ensure all functions return the correct string based on the given conditions
"""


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
    
    Task: Classify the patient's risk level and return:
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
    
    Task: Write an if-elif-else statement that returns:
    - "Low Resolution" if width < 512
    - "Medium Resolution" for 512 ≤ width ≤ 1024
    - "High Resolution" otherwise
    
    Hint: Extract the width from the resolution string first
    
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
    
    Task: Determine and return contrast type:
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
    
    Task: Classify and return scan time status:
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
    
    Task: Classify and return motion artifacts:
    - "Minimal artifact" if motion_level == 1
    - "Moderate artifact" if 2 ≤ motion_level ≤ 3
    - "Severe artifact, re-scan required" otherwise
    
    Returns:
        str: The motion artifact classification
    """
    motion_level = 2
    
    # TODO: Write your if-elif-else statement here
    
    return None


def check_scan_time():
    """
    Assignment: Check Scan Completion Time
    
    Given: scan_time = 12.5 (in minutes)
    
    Task: Write an if-else statement that returns:
    - "Scan completed successfully" if scan time < 15 minutes
    - "Scan took too long" otherwise
    
    Returns:
        str: The scan completion status
    """
    scan_time = 12.5
    
    # TODO: Write your if-else statement here
    
    return None


def contrast_injection_decision():
    """
    Assignment: Contrast Injection Decision
    
    Given: patient_weight = 75 (in kg)
    
    Task: Write an if-else statement that returns:
    - "Inject contrast" if patient_weight > 70
    - "No contrast needed" otherwise
    
    Returns:
        str: The contrast injection decision
    """
    patient_weight = 75
    
    # TODO: Write your if-else statement here
    
    return None


def abnormal_suv_detection():
    """
    Assignment: Abnormal SUV Detection
    
    Given: suv = 4.2 (PET scan SUV value)
    
    Task: Write an if-else statement that returns:
    - "Abnormal" if SUV > 3.5
    - "Normal" otherwise
    
    Returns:
        str: The SUV classification
    """
    suv = 4.2
    
    # TODO: Write your if-else statement here
    
    return None


def patient_age_validation():
    """
    Assignment: Patient Age Validation for MRI
    
    Given: age = 16
    
    Task: Write an if-else statement that returns:
    - "Eligible for MRI" if patient is 18 or older
    - "MRI not recommended for minors" otherwise
    
    Returns:
        str: The MRI eligibility decision
    """
    age = 16
    
    # TODO: Write your if-else statement here
    
    return None


def check_if_grayscale():
    """
    Assignment: Check Image Type
    
    Given: channels = 1
    
    Task: Write an if-else statement that returns:
    - "Grayscale Image" if channels == 1
    - "Color Image" otherwise
    
    Returns:
        str: The image type classification
    """
    channels = 1
    
    # TODO: Write your if-else statement here
    
    return None


def check_scan_urgency():
    """
    Assignment: Check Scan Urgency
    
    Given: priority = "high"
    
    Task: Write an if-else statement that returns:
    - "Urgent scan, process immediately" if priority == "high"
    - "Regular scan, process as scheduled" otherwise
    
    Returns:
        str: The scan urgency classification
    """
    priority = "high"
    
    # TODO: Write your if-else statement here
    
    return None