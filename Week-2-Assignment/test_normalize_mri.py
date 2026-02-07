"""
Run with: pytest test_normalize_mri.py -v
"""

import pytest
import numpy as np
from normalize_mri import normalize_mri


class TestNormalizeMRI:
    
    def test_simple_1d_array(self):
        """Test normalization of simple 1D array"""
        image = np.array([0, 50, 100, 150, 200])
        result = normalize_mri(image)
        expected = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_2d_array(self):
        """Test normalization of 2D array"""
        image = np.array([[0, 100], [50, 200]])
        result = normalize_mri(image)
        expected = np.array([[0.0, 0.5], [0.25, 1.0]])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_uniform_values(self):
        """Test with all identical values (edge case)"""
        image = np.array([100, 100, 100])
        result = normalize_mri(image)
        expected = np.array([0., 0., 0.])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_range_0_to_255(self):
        """Test typical grayscale image range (0-255)"""
        image = np.array([0, 64, 128, 192, 255])
        result = normalize_mri(image)
        expected = np.array([0.0, 0.25098039, 0.50196078, 0.75294118, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_negative_values(self):
        """Test with negative values"""
        image = np.array([-100, -50, 0, 50, 100])
        result = normalize_mri(image)
        expected = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_float_values(self):
        """Test with float values"""
        image = np.array([10.5, 20.3, 30.8, 40.1])
        result = normalize_mri(image)
        min_val = 10.5
        max_val = 40.1
        expected = (image - min_val) / (max_val - min_val)
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_single_element(self):
        """Test with single element array"""
        image = np.array([100])
        result = normalize_mri(image)
        expected = np.array([0.])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_two_elements_different(self):
        """Test with two different elements"""
        image = np.array([50, 150])
        result = normalize_mri(image)
        expected = np.array([0.0, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_two_elements_same(self):
        """Test with two identical elements"""
        image = np.array([100, 100])
        result = normalize_mri(image)
        expected = np.array([0., 0.])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_3d_array(self):
        """Test with 3D array (like RGB or multi-slice MRI)"""
        image = np.array([[[0, 50], [100, 150]], [[25, 75], [125, 200]]])
        result = normalize_mri(image)
        expected = np.array([[[0.0, 0.25], [0.5, 0.75]], [[0.125, 0.375], [0.625, 1.0]]])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_preserves_shape(self):
        """Test that output shape matches input shape"""
        image = np.array([[1, 2, 3], [4, 5, 6]])
        result = normalize_mri(image)
        assert result.shape == image.shape, f"Expected shape {image.shape}, got {result.shape}"
    
    def test_output_range(self):
        """Test that output values are in [0, 1] range"""
        image = np.array([10, 50, 100, 200, 500])
        result = normalize_mri(image)
        assert np.all(result >= 0), "All values should be >= 0"
        assert np.all(result <= 1), "All values should be <= 1"
    
    def test_min_becomes_zero(self):
        """Test that minimum value becomes 0"""
        image = np.array([100, 200, 300, 400])
        result = normalize_mri(image)
        assert np.isclose(result.min(), 0.0), f"Minimum should be 0, got {result.min()}"
    
    def test_max_becomes_one(self):
        """Test that maximum value becomes 1"""
        image = np.array([100, 200, 300, 400])
        result = normalize_mri(image)
        assert np.isclose(result.max(), 1.0), f"Maximum should be 1, got {result.max()}"
    
    def test_return_type(self):
        """Test that function returns a numpy array"""
        image = np.array([1, 2, 3, 4, 5])
        result = normalize_mri(image)
        assert isinstance(result, np.ndarray), f"Expected numpy.ndarray, got {type(result)}"
    
    def test_large_range(self):
        """Test with very large range of values"""
        image = np.array([0, 1000, 5000, 10000])
        result = normalize_mri(image)
        expected = np.array([0.0, 0.1, 0.5, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_small_range(self):
        """Test with very small range of values"""
        image = np.array([100.0, 100.1, 100.2, 100.3])
        result = normalize_mri(image)
        expected = np.array([0.0, 0.33333333, 0.66666667, 1.0])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)
    
    def test_typical_mri_values(self):
        """Test with typical MRI intensity values"""
        image = np.array([[500, 800, 1200], [600, 1000, 1500], [400, 900, 1400]])
        result = normalize_mri(image)
        assert np.isclose(result.min(), 0.0), "Min should be normalized to 0"
        assert np.isclose(result.max(), 1.0), "Max should be normalized to 1"
        assert result.shape == (3, 3), "Shape should be preserved"
    
    def test_random_values(self):
        """Test with random values"""
        np.random.seed(42)
        image = np.random.randint(0, 1000, size=(10, 10))
        result = normalize_mri(image)
        assert np.all(result >= 0) and np.all(result <= 1), "All values should be in [0, 1]"
        assert result.shape == (10, 10), "Shape should be preserved"
    
    def test_zeros_array(self):
        """Test with array of all zeros"""
        image = np.array([0, 0, 0, 0])
        result = normalize_mri(image)
        expected = np.array([0., 0., 0., 0.])
        np.testing.assert_array_almost_equal(result, expected, decimal=5)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])