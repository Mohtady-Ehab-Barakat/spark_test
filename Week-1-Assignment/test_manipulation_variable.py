"""
Run with: pytest test_manipulation_variable.py -v
"""

import pytest
from manipulation_variable import (
    basic_variable,
    calculate_mri_difference,
    modify_scan_type,
    check_abnormality,
    convert_suv
)


class TestVariableManipulation:
    
    def test_basic_variable(self):
        result = basic_variable()
        assert result == str, f"Expected <class 'str'>, got {result}"
    
    def test_calculate_mri_difference(self):
        result = calculate_mri_difference()
        assert isinstance(result, (int, float)), f"Expected number, got {type(result)}"
        assert result == 5.5, f"Expected 5.5, got {result}"
    
    def test_modify_scan_type(self):
        result = modify_scan_type()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "FMRI MRI", f"Expected 'FMRI MRI', got '{result}'"
    
    def test_check_abnormality(self):
        result = check_abnormality()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        expected = "Abnormality detected in the CT scan. Further investigation required."
        assert result == expected, f"Expected '{expected}', got '{result}'"
    
    def test_convert_suv(self):
        result = convert_suv()
        assert isinstance(result, float), f"Expected float, got {type(result)}"
        assert abs(result - 4.18) < 0.01, f"Expected 4.18, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])