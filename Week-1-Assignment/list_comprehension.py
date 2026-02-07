"""
Medical Imaging Programming Assignment: List Comprehension

Instructions:
- Complete each function by writing the required list comprehension
- Replace the TODO comments with your code
- Test your functions using the test section at the bottom
- All functions should return lists, not None
"""


def generate_scan_ids():
    """
    Exercise 1: Generate Scan IDs
    
    Task: Generate a list of scan IDs from 1001 to 1010 using list comprehension
    
    Hint: Use range(1001, 1011) to generate numbers from 1001 to 1010
    
    Returns:
        list: List of scan IDs from 1001 to 1010
    
    Expected output: [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010]
    """
    # TODO: Use list comprehension to generate scan IDs
    scan_ids = None
    return scan_ids


def filter_scan_times():
    """
    Exercise 2: Filter Long Scan Times
    
    Given: scan_times = [5.2, 12.8, 9.3, 15.1, 7.4]
    
    Task: Use list comprehension to create a new list with times greater than 10 minutes
    
    Returns:
        list: List of scan times greater than 10 minutes
    
    Expected output: [12.8, 15.1]
    """
    scan_times = [5.2, 12.8, 9.3, 15.1, 7.4]
    
    # TODO: Use list comprehension to filter times > 10
    long_scans = None
    return long_scans


def extract_patient_names():
    """
    Exercise 3: Extract Patient Names
    
    Given: A list of patient dictionaries with Name and Age keys
    
    Task: Extract all patient names using list comprehension
    
    Returns:
        list: List of patient names
    
    Expected output: ["Alice", "Bob", "Charlie"]
    """
    patients = [
        {"Name": "Alice", "Age": 45},
        {"Name": "Bob", "Age": 60},
        {"Name": "Charlie", "Age": 35}
    ]
    
    # TODO: Use list comprehension to extract names
    patient_names = None
    return patient_names


def get_image_widths():
    """
    Exercise 4: Extract Image Widths
    
    Given: resolutions = ["256x256", "512x512", "1024x1024"]
    
    Task: Extract only the width values as integers using list comprehension
    
    Hint: Use split('x')[0] to get width, then convert to int
    
    Returns:
        list: List of width values as integers
    
    Expected output: [256, 512, 1024]
    """
    resolutions = ["256x256", "512x512", "1024x1024"]
    
    # TODO: Use list comprehension to extract width values
    widths = None
    return widths


def classify_suv_values():
    """
    Exercise 5: Classify SUV Values
    
    Given: suv_values = [2.3, 4.1, 1.8, 5.6, 3.9]
    
    Task: Classify them as "high" if > 3.5, otherwise "low" using list comprehension
    
    Returns:
        list: List of classifications ("high" or "low")
    
    Expected output: ["low", "high", "low", "high", "high"]
    """
    suv_values = [2.3, 4.1, 1.8, 5.6, 3.9]
    
    # TODO: Use list comprehension to classify values
    classifications = None
    return classifications


def generate_report_titles():
    """
    Exercise 6: Generate Report Titles
    
    Given: modalities = ["MRI", "CT", "X-ray"]
    
    Task: Create report titles for each modality (e.g., "MRI Report", "CT Report")
    
    Returns:
        list: List of report titles
    
    Expected output: ["MRI Report", "CT Report", "X-ray Report"]
    """
    modalities = ["MRI", "CT", "X-ray"]
    
    # TODO: Use list comprehension to generate report titles
    reports = None
    return reports


def filter_scan_durations():
    """
    Exercise 7: Filter Scan Durations
    
    Given: scan_durations = [20, 25, 30, 12, 40, 15]
    
    Task: Filter out scan times greater than 30 minutes (keep only times <= 30)
    
    Returns:
        list: List of scan durations <= 30 minutes
    
    Expected output: [20, 25, 30, 12, 15]
    """
    scan_durations = [20, 25, 30, 12, 40, 15]
    
    # TODO: Use list comprehension to filter durations
    filtered_times = None
    return filtered_times


def get_even_indexed_slices():
    """
    Exercise 8: Extract Even-Indexed Values
    
    Given: slice_thicknesses = [1.5, 3.0, 2.5, 4.0, 5.0, 6.5]
    
    Task: Extract values at even indices (0, 2, 4, ...) using list comprehension
    
    Hint: Use enumerate() to get both index and value
    
    Returns:
        list: List of values at even indices
    
    Expected output: [1.5, 2.5, 5.0]
    """
    slice_thicknesses = [1.5, 3.0, 2.5, 4.0, 5.0, 6.5]
    
    # TODO: Use list comprehension to get even-indexed values
    even_indexed = None
    return even_indexed
