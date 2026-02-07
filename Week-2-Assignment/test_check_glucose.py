"""
Run with: pytest test_check_glucose.py -v
"""

import pytest
from check_glucose import check_glucose


class TestCheckGlucose:
    
    def test_diabetes_high_value(self):
        """Test diabetes classification with high glucose level"""
        result = check_glucose(250)
        assert result == "Diabetes", f"Expected 'Diabetes', got '{result}'"
    
    def test_diabetes_just_above_threshold(self):
        """Test diabetes classification just above 200"""
        result = check_glucose(201)
        assert result == "Diabetes", f"Expected 'Diabetes', got '{result}'"
    
    def test_diabetes_very_high(self):
        """Test diabetes classification with very high glucose"""
        result = check_glucose(350)
        assert result == "Diabetes", f"Expected 'Diabetes', got '{result}'"
    
    def test_prediabetes_middle_range(self):
        """Test prediabetes classification in middle of range"""
        result = check_glucose(175)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_prediabetes_lower_boundary(self):
        """Test prediabetes classification at lower boundary (140)"""
        result = check_glucose(140)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_prediabetes_upper_boundary(self):
        """Test prediabetes classification at upper boundary (199)"""
        result = check_glucose(199)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_prediabetes_at_200(self):
        """Test prediabetes classification at 200"""
        result = check_glucose(200)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_prediabetes_mid_high(self):
        """Test prediabetes classification in upper range"""
        result = check_glucose(180)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_normal_typical_value(self):
        """Test normal classification with typical glucose level"""
        result = check_glucose(100)
        assert result == "Normal", f"Expected 'Normal', got '{result}'"
    
    def test_normal_just_below_threshold(self):
        """Test normal classification just below prediabetes threshold"""
        result = check_glucose(139)
        assert result == "Normal", f"Expected 'Normal', got '{result}'"
    
    def test_normal_low_value(self):
        """Test normal classification with low glucose level"""
        result = check_glucose(70)
        assert result == "Normal", f"Expected 'Normal', got '{result}'"
    
    def test_normal_very_low(self):
        """Test normal classification with very low glucose"""
        result = check_glucose(50)
        assert result == "Normal", f"Expected 'Normal', got '{result}'"
    
    def test_float_input_diabetes(self):
        """Test with float input in diabetes range"""
        result = check_glucose(250.5)
        assert result == "Diabetes", f"Expected 'Diabetes', got '{result}'"
    
    def test_float_input_prediabetes(self):
        """Test with float input in prediabetes range"""
        result = check_glucose(175.8)
        assert result == "Prediabetes", f"Expected 'Prediabetes', got '{result}'"
    
    def test_float_input_normal(self):
        """Test with float input in normal range"""
        result = check_glucose(99.5)
        assert result == "Normal", f"Expected 'Normal', got '{result}'"
    
    def test_return_type(self):
        """Test that function returns a string"""
        result = check_glucose(100)
        assert isinstance(result, str), f"Expected str, got {type(result)}"
    
    def test_return_values_are_valid(self):
        """Test that function only returns valid classifications"""
        valid_classifications = ["Diabetes", "Prediabetes", "Normal"]
        result = check_glucose(150)
        assert result in valid_classifications, f"Invalid classification returned: '{result}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])