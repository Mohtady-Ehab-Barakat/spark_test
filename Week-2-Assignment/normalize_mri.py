"""
Instructions:
- Complete the normalize_mri function to normalize pixel values to range [0, 1]
- Use NumPy operations for efficient array manipulation
- Replace 'pass' with your code
- Test your function using: pytest test_normalize_mri.py -v
"""

import numpy as np


def normalize_mri(image_array):
    """
    Assignment: Normalize MRI Pixel Values
    
    Task: Normalize pixel values in an MRI scan to the range [0, 1] using min-max normalization.
    
    Normalization Formula (Min-Max Scaling):
    normalized_value = (value - min) / (max - min)
    
    Requirements:
    - Use NumPy operations (no loops needed)
    - Apply min-max normalization formula
    - Handle edge case: if all values are the same, return array of zeros
    - Return a NumPy array of the same shape as input
    
    Args:
        image_array (numpy.ndarray): MRI image array with pixel intensity values
    
    Returns:
        numpy.ndarray: Normalized array with values in range [0, 1]
    
    Examples:
        image = np.array([0, 50, 100, 150, 200])
        normalize_mri(image) -> array([0.0, 0.25, 0.5, 0.75, 1.0])
    """
    # TODO: Implement min-max normalization using NumPy operations
    
    pass  # Replace this with your code