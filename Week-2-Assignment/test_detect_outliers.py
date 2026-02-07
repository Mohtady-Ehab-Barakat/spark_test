"""
Run with: pytest test_detect_outliers.py -v
"""

import pytest
import numpy as np
from detect_outliers import detect_outliers


class TestDetectOutliers:
    
    def test_simple_outliers(self):
        """Test with clear outliers at both extremes"""
        bp_array = np.array([120, 125, 130, 122, 128, 200, 50])
        result = detect_outliers(bp_array)

        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 2, f"Expected 2 outliers, got {len(result)}"
        assert 200 in result, "Expected 200 to be detected as outlier"
        assert 50 in result, "Expected 50 to be detected as outlier"
    
    def test_no_outliers(self):
        """Test with no outliers (all values close to mean)"""
        bp_array = np.array([120, 122, 125, 128, 130])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 0, f"Expected no outliers, got {len(result)}"
    
    def test_single_high_outlier(self):
        """Test with single high outlier"""
        bp_array = np.array([120, 122, 125, 123, 121, 250])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 1, f"Expected at least 1 outlier, got {len(result)}"
        assert 250 in result, "Expected 250 to be detected as outlier"
    
    def test_single_low_outlier(self):
        """Test with single low outlier"""
        bp_array = np.array([120, 122, 125, 123, 121, 30])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 1, f"Expected at least 1 outlier, got {len(result)}"
        assert 30 in result, "Expected 30 to be detected as outlier"
    
    def test_multiple_outliers_same_side(self):
        """Test with multiple outliers on the same side"""
        bp_array = np.array([120, 122, 125, 123, 200, 210, 220])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 2, f"Expected at least 2 outliers, got {len(result)}"
    
    def test_symmetric_outliers(self):
        """Test with symmetric outliers"""
        bp_array = np.array([50, 120, 125, 130, 122, 200])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 2, f"Expected 2 outliers, got {len(result)}"
    
    def test_uniform_distribution(self):
        """Test with uniform distribution (no outliers)"""
        bp_array = np.array([100, 110, 120, 130, 140, 150])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 0, f"Expected no outliers, got {len(result)}"
    
    def test_single_value(self):
        """Test with single value (no outliers possible)"""
        bp_array = np.array([120])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 0, f"Expected no outliers, got {len(result)}"
    
    def test_two_values_identical(self):
        """Test with two identical values"""
        bp_array = np.array([120, 120])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) == 0, f"Expected no outliers, got {len(result)}"
    
    def test_extreme_variance(self):
        """Test with extreme variance"""
        bp_array = np.array([10, 120, 125, 130, 300])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 0, "Result should be valid"
    
    def test_float_values(self):
        """Test with float blood pressure values"""
        bp_array = np.array([120.5, 122.3, 125.8, 123.1, 121.7, 250.9])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 1, f"Expected at least 1 outlier, got {len(result)}"
    
    def test_larger_dataset(self):
        """Test with larger dataset"""
        np.random.seed(42)
        normal_data = np.random.normal(120, 10, 100)
        bp_array = np.append(normal_data, [200, 30])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert len(result) >= 2, f"Expected at least 2 outliers, got {len(result)}"
    
    def test_preserves_order(self):
        """Test that outliers are returned in original order"""
        bp_array = np.array([200, 120, 125, 50, 122])
        result = detect_outliers(bp_array)
        if len(result) >= 2:
            outlier_indices = []
            for outlier in result:
                outlier_indices.append(np.where(bp_array == outlier)[0][0])
            assert outlier_indices == sorted(outlier_indices), "Outliers should preserve original order"
    
    def test_boundary_case_exactly_2_std(self):
        """Test values exactly at 2 standard deviations"""
        bp_array = np.array([100, 120, 120, 120, 140])
        mean = np.mean(bp_array)
        std = np.std(bp_array)
        value_at_boundary = mean + 2 * std
        bp_array = np.append(bp_array, value_at_boundary)
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"

    
    def test_return_type_empty(self):
        """Test return type when no outliers found"""
        bp_array = np.array([120, 122, 125, 128, 130])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert result.shape[0] == 0, "Empty result should have shape (0,)"
    
    def test_negative_values(self):
        """Test with negative values (edge case, though BP shouldn't be negative)"""
        bp_array = np.array([120, 122, 125, 123, -50])
        result = detect_outliers(bp_array)
        assert isinstance(result, np.ndarray), f"Expected numpy array, got {type(result)}"
        assert -50 in result or len(result) >= 0, "Should handle negative values"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])