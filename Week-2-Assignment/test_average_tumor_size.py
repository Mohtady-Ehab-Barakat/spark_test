"""
Run with: pytest test_average_tumor_size.py -v
"""

import pytest
from average_tumor_size import average_tumor_size


class TestAverageTumorSize:
    
    def test_normal_case_three_values(self):
        """Test average with three different values"""
        result = average_tumor_size([10.5, 12.3, 8.7])
        expected = 10.5
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_identical_values(self):
        """Test average with identical values"""
        result = average_tumor_size([5.0, 5.0, 5.0, 5.0])
        expected = 5.0
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_single_value(self):
        """Test average with single measurement"""
        result = average_tumor_size([15.2])
        expected = 15.2
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_empty_list(self):
        """Test average with empty list"""
        result = average_tumor_size([])
        expected = 0
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_two_values(self):
        """Test average with two values"""
        result = average_tumor_size([8.0, 12.0])
        expected = 10.0
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_large_list(self):
        """Test average with many values"""
        sizes = [10.0, 20.0, 30.0, 40.0, 50.0]
        result = average_tumor_size(sizes)
        expected = 30.0
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_integer_values(self):
        """Test average with integer measurements"""
        result = average_tumor_size([10, 20, 30])
        expected = 20.0
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_mixed_integer_float(self):
        """Test average with mixed int and float values"""
        result = average_tumor_size([10, 15.5, 20.5])
        expected = 15.333333
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_very_small_values(self):
        """Test average with very small measurements"""
        result = average_tumor_size([0.5, 0.3, 0.8])
        expected = 0.533333
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_very_large_values(self):
        """Test average with large measurements"""
        result = average_tumor_size([100.0, 150.0, 200.0])
        expected = 150.0
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"
    
    def test_return_type(self):
        """Test that function returns a float or int"""
        result = average_tumor_size([10.0, 20.0])
        assert isinstance(result, (int, float)), f"Expected numeric type, got {type(result)}"
    
    def test_decimal_precision(self):
        """Test average calculation with decimal precision"""
        result = average_tumor_size([10.1, 10.2, 10.3])
        expected = 10.2
        assert abs(result - expected) < 0.01, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])