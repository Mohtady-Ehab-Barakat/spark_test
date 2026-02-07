"""
Medical Imaging Programming Assignment: Lists and Dictionaries

Instructions:
- Complete each function by writing the required list/dictionary operations
- Replace the TODO comments with your code
- Test your functions using the test section at the bottom
- Ensure all functions return the correct data structures, not None
"""


def create_modalities_list():
    """
    Exercise 1: Basic List Operations
    
    Task: 
    1. Create a list with ["X-ray", "CT", "MRI", "Ultrasound"]
    2. Add "PET" to the list
    
    Returns:
        list: List of imaging modalities including PET
    
    Expected output: ["X-ray", "CT", "MRI", "Ultrasound", "PET"]
    """
    # TODO: Create the initial list
    imaging_modalities = None
    
    # TODO: Add "PET" to the list
    
    return imaging_modalities


def get_first_two_times():
    """
    Exercise 2: Indexing and Slicing Lists
    
    Given: scan_times = [12.5, 8.0, 15.2, 10.3]
    
    Task: Get the first two values using list slicing
    
    Hint: Use slicing with [start:end] notation
    
    Returns:
        list: First two scan times
    
    Expected output: [12.5, 8.0]
    """
    scan_times = [12.5, 8.0, 15.2, 10.3]
    
    # TODO: Return first two elements using slicing
    return None


def update_scan_quality():
    """
    Exercise 3: Modifying Lists
    
    Given: scan_quality = ["high", "medium", "low", "medium"]
    
    Task: Replace "low" with "high"
    
    Hint: Find the index of "low" and update it, or use list methods
    
    Returns:
        list: Updated scan quality list
    
    Expected output: ["high", "medium", "high", "medium"]
    """
    scan_quality = ["high", "medium", "low", "medium"]
    
    # TODO: Replace "low" with "high"
    
    return scan_quality


def get_patient_info():
    """
    Exercise 4: Create a Dictionary
    
    Task: Create a dictionary with the following patient information:
    - "ID": 101
    - "Name": "Alice"
    - "Age": 45
    - "Modality": "MRI"
    
    Returns:
        dict: Patient information dictionary
    
    Expected output: {"ID": 101, "Name": "Alice", "Age": 45, "Modality": "MRI"}
    """
    # TODO: Create and return the patient dictionary
    return None


def update_scan_parameters():
    """
    Exercise 5: Updating Dictionary Entries
    
    Given: A scan_parameters dictionary with initial values
    
    Task: Update the following values:
    - slice_thickness: 1.5
    - contrast_used: True
    
    Returns:
        dict: Updated scan parameters dictionary
    
    Expected output: {"modality": "CT", "slice_thickness": 1.5, "contrast_used": True}
    """
    scan_parameters = {
        "modality": "CT",
        "slice_thickness": 3.0,
        "contrast_used": False
    }
    
    # TODO: Update the dictionary values
    
    return scan_parameters


def create_image_metadata():
    """
    Exercise 6: Create Image Metadata Dictionary
    
    Task: Create a dictionary with the following image metadata:
    - "resolution": "512x512"
    - "scan_type": "MRI"
    - "bit_depth": 16
    
    Returns:
        dict: Image metadata dictionary
    
    Expected output: {"resolution": "512x512", "scan_type": "MRI", "bit_depth": 16}
    """
    # TODO: Create and return the metadata dictionary
    return None


def create_patients_data():
    """
    Exercise 7: Create Nested Dictionary
    
    Task: Create a nested dictionary for two patients:
    - Patient 101: {"Name": "Alice", "Age": 45, "Scan_Type": "MRI"}
    - Patient 102: {"Name": "Bob", "Age": 50, "Scan_Type": "CT"}
    
    The outer dictionary should use patient IDs as keys
    
    Returns:
        dict: Nested dictionary with patient data
    
    Expected output: {
        101: {"Name": "Alice", "Age": 45, "Scan_Type": "MRI"},
        102: {"Name": "Bob", "Age": 50, "Scan_Type": "CT"}
    }
    """
    # TODO: Create and return the nested dictionary
    return None

