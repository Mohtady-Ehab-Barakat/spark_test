"""
Run with: pytest test_if_else_statements.py -v
"""

import pytest
from if_else_statements import (
    check_scan_time,
    contrast_injection_decision,
    abnormal_suv_detection,
    patient_age_validation,
    check_if_grayscale,
    check_scan_urgency
)


class TestIfElseStatements:
    
    def test_check_scan_time(self):
        result = check_scan_time()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Scan completed successfully", f"Expected 'Scan completed successfully', got '{result}'"
    
    def test_contrast_injection_decision(self):
        result = contrast_injection_decision()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Inject contrast", f"Expected 'Inject contrast', got '{result}'"
    
    def test_abnormal_suv_detection(self):
        result = abnormal_suv_detection()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Abnormal", f"Expected 'Abnormal', got '{result}'"
    
    def test_patient_age_validation(self):
        result = patient_age_validation()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "MRI not recommended for minors", f"Expected 'MRI not recommended for minors', got '{result}'"
    
    def test_check_if_grayscale(self):
        result = check_if_grayscale()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Grayscale Image", f"Expected 'Grayscale Image', got '{result}'"
    
    def test_check_scan_urgency(self):
        result = check_scan_urgency()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Urgent scan, process immediately", f"Expected 'Urgent scan, process immediately', got '{result}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])