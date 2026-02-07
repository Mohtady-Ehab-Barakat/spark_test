"""
Instructions:
- Complete the find_cancerous_cell function using break and continue statements
- Use 'break' to stop once a cancerous cell is found
- Use 'continue' to skip unlabeled cells (None values)
- Replace 'pass' with your code
- Test your function using: pytest test_find_cancerous_cell.py -v
"""


def find_cancerous_cell(cells):
    """
    Assignment: Find First Cancerous Cell with Break and Continue
    
    Task: Loop through a list of cell samples to find the first cancerous cell.
    
    Requirements:
    - Use a loop to iterate through the cells list
    - Use 'continue' to skip None values (unlabeled cells)
    - Use 'break' to stop immediately when first cancerous cell is found
    - Return the index (position) of the first cancerous cell
    - Return -1 if no cancerous cell is found
    
    Args:
        cells (list): List of cell sample classifications ("cancerous", "normal", or None)
    
    Returns:
        int: Index of first cancerous cell, or -1 if not found
    
    Examples:
        find_cancerous_cell(["normal", "cancerous", "normal"]) -> 1
        find_cancerous_cell(["normal", None, "cancerous", "normal"]) -> 2
        find_cancerous_cell([None, None, "cancerous"]) -> 2
        find_cancerous_cell(["normal", "normal", "normal"]) -> -1
        find_cancerous_cell([None, None, None]) -> -1
        find_cancerous_cell([]) -> -1
    """
    # TODO: Implement function using loop with break and continue statements
    
    pass  # Replace this with your code