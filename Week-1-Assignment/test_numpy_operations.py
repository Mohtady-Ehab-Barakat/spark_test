"""
Run with: pytest test_numpy_operations.py -v
"""

import pytest
import numpy as np
from numpy_operations import (
    find_scan_time_range,
    calculate_mean_suv,
    normalize_suv_values,
    threshold_scan_times,
    transform_pixel_intensities,
    count_threshold_pixels
)


class TestNumpyOperations:
    
    def test_find_scan_time_range(self):
        result = find_scan_time_range()
        assert isinstance(result, tuple), f"Expected tuple, got {type(result)}"
        assert len(result) == 2, f"Expected tuple of length 2, got {len(result)}"
        assert result == (8.0, 15.2), f"Expected (8.0, 15.2), got {result}"
    
    def test_calculate_mean_suv(self):
        result = calculate_mean_suv()
        assert isinstance(result, (float, np.floating)), f"Expected float, got {type(result)}"
        assert abs(result - 3.54) < 0.01, f"Expected 3.54, got {result}"
    
    def test_normalize_suv_values(self):
        result = normalize_suv_values()
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        expected = np.array([0.13157895, 0.60526316, 0., 1., 0.55263158])
        np.testing.assert_array_almost_equal(result, expected, decimal=2)
    
    def test_threshold_scan_times(self):
        result = threshold_scan_times()
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        expected = np.array(['Long', 'Short', 'Long', 'Long'])
        np.testing.assert_array_equal(result, expected)
    
    def test_transform_pixel_intensities(self):
        result = transform_pixel_intensities()
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        expected = np.array([2.302585, 3.912023, 4.605170, 5.298317])
        np.testing.assert_array_almost_equal(result, expected, decimal=2)
    
    def test_count_threshold_pixels(self):
        result = count_threshold_pixels()
        assert isinstance(result, (int, np.integer)), f"Expected int, got {type(result)}"
        assert result == 2, f"Expected 2, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])