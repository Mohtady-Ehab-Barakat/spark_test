"""
Medical Imaging Programming Assignment: NumPy Operations

Instructions:
- Complete each function by writing the required NumPy operations
- Replace the TODO comments and None values with your code
- Test your functions using the test section at the bottom
- Ensure all functions return the correct data types, not None
- Import numpy as np is already done at the top
"""

import numpy as np


def find_scan_time_range():
    """
    Exercise 1: Find Minimum and Maximum Scan Times
    
    Given: scan_times = np.array([12.5, 8.0, 15.2, 10.3])
    
    Task: Find the minimum and maximum scan times using NumPy functions
    
    Hint: Use np.min() and np.max() or array.min() and array.max()
    
    Returns:
        tuple: (minimum scan time, maximum scan time)
    
    Expected output: (8.0, 15.2)
    """
    scan_times = np.array([12.5, 8.0, 15.2, 10.3])
    
    # TODO: Find min and max values
    min_time = None
    max_time = None
    
    return min_time, max_time


def calculate_mean_suv():
    """
    Exercise 2: Calculate Mean SUV Value
    
    Given: suv_values = np.array([2.3, 4.1, 1.8, 5.6, 3.9])
    
    Task: Calculate the mean SUV value using NumPy
    
    Hint: Use np.mean() or array.mean()
    
    Returns:
        float: Mean SUV value
    
    Expected output: 3.54
    """
    suv_values = np.array([2.3, 4.1, 1.8, 5.6, 3.9])
    
    # TODO: Calculate mean value
    mean_suv = None
    
    return mean_suv


def normalize_suv_values():
    """
    Exercise 3: Normalize SUV Values
    
    Given: suv_values = np.array([2.3, 4.1, 1.8, 5.6, 3.9])
    
    Task: Normalize SUV values using min-max normalization:
    Formula: (value - min) / (max - min)
    
    Hint: Find min and max first, then apply the formula to the entire array
    
    Returns:
        numpy.ndarray: Array of normalized SUV values (between 0 and 1)
    
    Expected output: Approximately [0.131, 0.605, 0.0, 1.0, 0.552]
    """
    suv_values = np.array([2.3, 4.1, 1.8, 5.6, 3.9])
    
    # TODO: Implement normalization
    normalized_suv = None
    
    return normalized_suv


def threshold_scan_times():
    """
    Exercise 4: Threshold Scan Times
    
    Given: scan_times = np.array([12.5, 8.0, 15.2, 10.3])
    
    Task: Create a string array where:
    - Values > 10 are labeled "Long"
    - Values <= 10 are labeled "Short"
    
    Hint: Use np.where() function
    
    Returns:
        numpy.ndarray: Array of scan time classifications
    
    Expected output: array(['Long', 'Short', 'Long', 'Long'], dtype='<U5')
    """
    scan_times = np.array([12.5, 8.0, 15.2, 10.3])
    
    # TODO: Implement thresholding
    thresholded_times = None
    
    return thresholded_times


def transform_pixel_intensities():
    """
    Exercise 5: Apply Log Transformation
    
    Given: pixel_intensities = np.array([10, 50, 100, 200])
    
    Task: Apply natural log transformation to pixel intensities
    
    Hint: Use np.log() for natural logarithm
    
    Returns:
        numpy.ndarray: Array of log-transformed intensities
    
    Expected output: Approximately [2.302, 3.912, 4.605, 5.298]
    """
    pixel_intensities = np.array([10, 50, 100, 200])
    
    # TODO: Apply log transformation
    transformed = None
    
    return transformed


def count_threshold_pixels():
    """
    Exercise 6: Count Pixels Above Threshold
    
    Given: ct_scan = np.array([120, 250, 300, 100])
    
    Task: Count the number of pixels with values > 200
    
    Hint: Use boolean indexing and len(), or np.sum() on boolean array
    
    Returns:
        int: Number of pixels above threshold
    
    Expected output: 2
    """
    ct_scan = np.array([120, 250, 300, 100])
    
    # TODO: Count pixels above threshold
    count = None
    
    return count
