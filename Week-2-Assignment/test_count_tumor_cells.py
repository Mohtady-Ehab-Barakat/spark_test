"""
Run with: pytest test_count_tumor_cells.py -v
"""

import pytest
import numpy as np
from count_tumor_cells import count_tumor_cells


class TestCountTumorCells:
    
    def test_simple_matrix_with_tumor_cells(self):
        """Test counting tumor cells in simple 3x3 matrix"""
        image = np.array([[0, 1, 0],
                         [1, 1, 0],
                         [0, 0, 1]])
        result = count_tumor_cells(image)
        expected = 4
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_matrix_all_zeros(self):
        """Test matrix with no tumor cells (all zeros)"""
        image = np.array([[0, 0, 0],
                         [0, 0, 0]])
        result = count_tumor_cells(image)
        expected = 0
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_matrix_all_nonzero(self):
        """Test matrix with all nonzero values"""
        image = np.array([[5, 3],
                         [2, 8]])
        result = count_tumor_cells(image)
        expected = 4
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_element_zero(self):
        """Test 1x1 matrix with zero"""
        image = np.array([[0]])
        result = count_tumor_cells(image)
        expected = 0
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_element_nonzero(self):
        """Test 1x1 matrix with nonzero value"""
        image = np.array([[5]])
        result = count_tumor_cells(image)
        expected = 1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_row(self):
        """Test single row matrix"""
        image = np.array([[0, 1, 0, 2, 0, 3]])
        result = count_tumor_cells(image)
        expected = 3
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_column(self):
        """Test single column matrix"""
        image = np.array([[0], [1], [0], [2], [3]])
        result = count_tumor_cells(image)
        expected = 3
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_larger_matrix(self):
        """Test larger 5x5 matrix"""
        image = np.array([[0, 1, 0, 1, 0],
                         [1, 0, 1, 0, 1],
                         [0, 1, 0, 1, 0],
                         [1, 0, 1, 0, 1],
                         [0, 1, 0, 1, 0]])
        result = count_tumor_cells(image)
        expected = 13
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_different_nonzero_values(self):
        """Test matrix with various nonzero values"""
        image = np.array([[0, 100, 0],
                         [50, 200, 150],
                         [0, 0, 255]])
        result = count_tumor_cells(image)
        expected = 5
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_negative_values(self):
        """Test matrix with negative values (should count as nonzero)"""
        image = np.array([[0, -1, 0],
                         [-2, 0, -3]])
        result = count_tumor_cells(image)
        expected = 3
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_float_values(self):
        """Test matrix with float values"""
        image = np.array([[0.0, 1.5, 0.0],
                         [2.3, 0.0, 3.7]])
        result = count_tumor_cells(image)
        expected = 3
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_rectangular_matrix_wide(self):
        """Test rectangular matrix (more columns than rows)"""
        image = np.array([[1, 0, 1, 0, 1],
                         [0, 1, 0, 1, 0]])
        result = count_tumor_cells(image)
        expected = 5
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_rectangular_matrix_tall(self):
        """Test rectangular matrix (more rows than columns)"""
        image = np.array([[1, 0],
                         [0, 1],
                         [1, 0],
                         [0, 1],
                         [1, 1]])
        result = count_tumor_cells(image)
        expected = 6
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_return_type(self):
        """Test that function returns an integer"""
        image = np.array([[0, 1], [1, 0]])
        result = count_tumor_cells(image)
        assert isinstance(result, (int, np.integer)), f"Expected int, got {type(result)}"
    
    def test_sparse_matrix(self):
        """Test matrix with very few tumor cells"""
        image = np.zeros((10, 10))
        image[2, 3] = 1
        image[7, 8] = 1
        image[5, 5] = 1
        result = count_tumor_cells(image)
        expected = 3
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])