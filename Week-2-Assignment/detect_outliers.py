"""
Instructions:
- Complete the detect_outliers function to identify outlier blood pressure readings
- Use NumPy functions to calculate mean and standard deviation
- Replace 'pass' with your code
- Test your function using: pytest test_detect_outliers.py -v
"""

import numpy as np


def detect_outliers(bp_array):
    """
    Assignment: Detect Outlier Blood Pressures
    
    Task: Identify blood pressure readings that are outliers using statistical methods.
    
    Outlier Definition:
    A value is considered an outlier if it is more than 2 standard deviations away 
    from the mean.
    
    Formula:
    - Calculate mean: μ = mean(bp_array)
    - Calculate standard deviation: σ = std(bp_array)
    - Outlier if: value < (μ - 2σ) OR value > (μ + 2σ)
    
    Requirements:
    - Use NumPy functions (np.mean(), np.std())
    - Return a NumPy array containing only the outlier values
    - Return an empty array if no outliers are found
    - Maintain the original order of outliers
    
    Args:
        bp_array (numpy.ndarray): Array of blood pressure readings in mmHg
    
    Returns:
        numpy.ndarray: Array containing only the outlier values
    
    Examples:
        bp_array = np.array([120, 125, 130, 122, 128, 200, 50])
        detect_outliers(bp_array) -> array([200, 50])
        
        bp_array = np.array([120, 122, 125, 128, 130])
        detect_outliers(bp_array) -> array([])
    """
    # TODO: Implement outlier detection using NumPy statistical functions
    
    pass  # Replace this with your code