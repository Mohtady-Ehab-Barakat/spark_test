"""
Medical Imaging Programming Assignment: While Loops

Instructions:
- Complete each function by writing the required while loop
- Replace the TODO comments with your code
- Test your functions using the test section at the bottom
- Ensure all functions return the correct data, not None
"""


def print_scan_timer(scan_time):
    """
    Exercise 1: MRI Scan Timer Simulation
    
    Given: scan_time (initial scan time in minutes)
    
    Task: Use a while loop to simulate an MRI scan timer
    - Print "Scanning... X minutes remaining" for each minute
    - Continue until time reaches 0
    - Add "Scan complete!" at the end
    
    Args:
        scan_time (int): Initial scan time in minutes
        
    Returns:
        list: List of status messages generated
    
    Expected output for scan_time=3:
    ["Scanning... 3 minutes remaining",
     "Scanning... 2 minutes remaining",
     "Scanning... 1 minutes remaining",
     "Scan complete!"]
    """
    messages = []
    
    # TODO: Implement while loop to generate timer messages
    
    messages.append("Scan complete!")
    return messages


def find_first_abnormal():
    """
    Exercise 2: Find First Abnormal SUV Value
    
    Given: suv_values = [2.3, 3.2, 4.1, 5.6, 3.0]
    
    Task: Use a while loop to find the first SUV value > 3.5
    
    Hint: Use an index variable to iterate through the list
    
    Returns:
        float: First SUV value greater than 3.5, or None if not found
    
    Expected output: 4.1
    """
    suv_values = [2.3, 3.2, 4.1, 5.6, 3.0]
    
    # TODO: Implement while loop to find first abnormal value
    
    return None


def reduce_motion_artifacts():
    """
    Exercise 3: Reduce Motion Level
    
    Given: motion_level = 5
    
    Task: Use a while loop to reduce motion_level from 5 to 1
    - Store each level (including 5 and 1) in the levels list
    - Decrease by 1 each iteration
    
    Returns:
        list: List of motion levels during reduction
    
    Expected output: [5, 4, 3, 2, 1]
    """
    motion_level = 5
    levels = []
    
    # TODO: Implement while loop to reduce motion level
    
    return levels


def print_patient_info():
    """
    Exercise 4: Format Patient Information
    
    Given: A patient dictionary with ID, Name, Age, and Modality
    
    Task: Use a while loop to create formatted strings for each key-value pair
    - Format: "Key: Value" (e.g., "ID: 101")
    - Process all key-value pairs in the dictionary
    
    Hint: Convert dictionary to a list of items and use an index
    
    Returns:
        list: List of formatted strings with patient information
    
    Expected output: 
    ["ID: 101", "Name: Alice", "Age: 45", "Modality: MRI"]
    """
    patient = {
        "ID": 101,
        "Name": "Alice",
        "Age": 45,
        "Modality": "MRI"
    }
    info_strings = []
    
    # TODO: Implement while loop to format patient information
    
    return info_strings

