"""
Medical Imaging Programming Assignment: Variable Manipulation

Instructions:
- Complete each function by writing the required variable operations
- Replace the TODO comments and None values with your code
- Test your functions using the test section at the bottom
- Ensure all functions return the correct data types, not None
"""


def basic_variable():
    """
    Exercise 1: Basic Variable Assignment
    
    Task: 
    1. Define a variable modality and assign it the value "MRI"
    2. Return the type of the variable
    
    Hint: Use type() function to get the variable type
    
    Returns:
        type: The type of the variable modality
    
    Expected output: <class 'str'>
    """
    # TODO: Create variable modality and assign "MRI"
    modality = None
    
    # TODO: Return the type of modality
    return None


def calculate_mri_difference():
    """
    Exercise 2: Numeric Operations
    
    Task: Calculate the difference in field strength between:
    - Research MRI: 7.0 Tesla
    - Clinical MRI: 1.5 Tesla
    
    Returns:
        float: The difference in Tesla (research_mri - clinical_mri)
    
    Expected output: 5.5
    """
    # TODO: Assign values to clinical_mri and research_mri
    clinical_mri = None  # Tesla
    research_mri = None  # Tesla
    
    # TODO: Calculate and return the difference
    return None


def modify_scan_type():
    """
    Exercise 3: String Manipulation
    
    Given: scan_type = "functional MRI"
    
    Task:
    1. Convert the string to uppercase
    2. Replace "FUNCTIONAL" with "FMRI"
    
    Hint: Use .upper() and .replace() methods
    
    Returns:
        str: The modified scan type string
    
    Expected output: "FMRI MRI"
    """
    scan_type = "functional MRI"
    
    # TODO: Convert to uppercase and replace "FUNCTIONAL" with "FMRI"
    modified_scan_type = None
    
    return modified_scan_type


def check_abnormality():
    """
    Exercise 4: Boolean Variables and Conditionals
    
    Given: abnormality_detected = True
    
    Task: Return appropriate message based on the boolean value:
    - If True: "Abnormality detected in the CT scan. Further investigation required."
    - If False: "No abnormalities detected in the CT scan."
    
    Returns:
        str: Message indicating whether abnormality was detected
    
    Expected output: "Abnormality detected in the CT scan. Further investigation required."
    """
    abnormality_detected = True
    
    # TODO: Write if-else condition and return appropriate message
    if None:  # Replace None with condition
        return None
    else:
        return None


def convert_suv():
    """
    Exercise 5: Type Conversion and Calculation
    
    Given: suv = "3.8" (as a string)
    
    Task:
    1. Convert suv to float
    2. Increase the value by 10%
    3. Return the adjusted value
    
    Hint: To increase by 10%, multiply by 1.10
    
    Returns:
        float: The adjusted SUV value
    
    Expected output: 4.18
    """
    suv = "3.8"
    
    # TODO: Convert suv to float
    suv_float = None
    
    # TODO: Increase value by 10% and return
    return None
