"""
Run with: pytest test_detect_arrhythmia.py -v
"""

import pytest
from detect_arrhythmia import detect_arrhythmia


class TestDetectArrhythmia:
    
    def test_mixed_normal_and_abnormal(self):
        """Test with mix of normal and abnormal readings"""
        result = detect_arrhythmia([72, 125, 45, 80, 135])
        expected = [125, 45, 135]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_normal_readings(self):
        """Test with all normal heart rates"""
        result = detect_arrhythmia([60, 70, 80, 90])
        expected = []
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_tachycardia(self):
        """Test with all high heart rates (tachycardia)"""
        result = detect_arrhythmia([130, 140, 150])
        expected = [130, 140, 150]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_bradycardia(self):
        """Test with all low heart rates (bradycardia)"""
        result = detect_arrhythmia([30, 40, 45])
        expected = [30, 40, 45]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_empty_list(self):
        """Test with empty list"""
        result = detect_arrhythmia([])
        expected = []
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_value_120(self):
        """Test with boundary value 120 (should NOT be included)"""
        result = detect_arrhythmia([120])
        expected = []
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_value_121(self):
        """Test with 121 (just above threshold, should be included)"""
        result = detect_arrhythmia([121])
        expected = [121]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_value_50(self):
        """Test with boundary value 50 (should NOT be included)"""
        result = detect_arrhythmia([50])
        expected = []
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_value_49(self):
        """Test with 49 (just below threshold, should be included)"""
        result = detect_arrhythmia([49])
        expected = [49]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_exact_boundaries(self):
        """Test with exact boundary values"""
        result = detect_arrhythmia([49, 50, 120, 121])
        expected = [49, 121]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_high_reading(self):
        """Test with single high reading"""
        result = detect_arrhythmia([150])
        expected = [150]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_low_reading(self):
        """Test with single low reading"""
        result = detect_arrhythmia([40])
        expected = [40]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_normal_reading(self):
        """Test with single normal reading"""
        result = detect_arrhythmia([75])
        expected = []
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_extreme_values(self):
        """Test with extreme heart rate values"""
        result = detect_arrhythmia([20, 200, 70])
        expected = [20, 200]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_many_readings(self):
        """Test with many readings"""
        result = detect_arrhythmia([60, 125, 70, 45, 80, 130, 90, 35, 100, 140])
        expected = [125, 45, 130, 35, 140]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_float_values(self):
        """Test with float heart rate values"""
        result = detect_arrhythmia([72.5, 125.8, 48.3, 80.1])
        expected = [125.8, 48.3]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_consecutive_abnormal(self):
        """Test with consecutive abnormal readings"""
        result = detect_arrhythmia([130, 135, 140, 145])
        expected = [130, 135, 140, 145]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_alternating_pattern(self):
        """Test with alternating normal and abnormal readings"""
        result = detect_arrhythmia([70, 130, 80, 40, 90, 125])
        expected = [130, 40, 125]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_return_type(self):
        """Test that function returns a list"""
        result = detect_arrhythmia([60, 70, 80])
        assert isinstance(result, list), f"Expected list, got {type(result)}"
    
    def test_preserves_order(self):
        """Test that returned list preserves original order"""
        result = detect_arrhythmia([125, 45, 135, 30])
        expected = [125, 45, 135, 30]
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])