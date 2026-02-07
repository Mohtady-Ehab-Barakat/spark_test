"""
Instructions:
- Complete the count_tumor_cells function to count nonzero pixels in a 2D image
- Use nested loops to iterate through the image matrix
- Replace 'pass' with your code
- Test your function using: pytest test_count_tumor_cells.py -v
"""

import numpy as np


def count_tumor_cells(image_matrix):
    """
    Assignment: Count Tumor Cells in MRI Image
    
    Task: Scan a 2D NumPy array representing an MRI scan and count all nonzero pixels,
    which represent tumor cells.
    
    Requirements:
    - Use nested loops to iterate through rows and columns
    - Count all pixels with nonzero values
    - Return the total count
    
    Args:
        image_matrix (numpy.ndarray): 2D array representing an MRI scan
                                      where nonzero values represent tumor cells
    
    Returns:
        int: Total count of nonzero pixels (tumor cells)
    
    Examples:
        image = np.array([[0, 1, 0],
                         [1, 1, 0],
                         [0, 0, 1]])
        count_tumor_cells(image) -> 4
        
        image = np.array([[0, 0, 0],
                         [0, 0, 0]])
        count_tumor_cells(image) -> 0
        
        image = np.array([[5, 3],
                         [2, 8]])
        count_tumor_cells(image) -> 4
    """
    # TODO: Implement tumor cell counting using nested loops
    
    pass  # Replace this with your code