"""
Run with: pytest test_if_elif_else_statements.py -v
"""

import pytest
from if_elif_else_statements import (
    scan_type_classification, 
    patient_risk_level, 
    image_resolution_classification, 
    determine_contrast_type, 
    scan_time_warning, 
    detect_motion_artifacts
)


class TestIfElifElseStatements:
    
    def test_scan_type_classification(self):
        result = scan_type_classification()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Magnetic Resonance Imaging", f"Expected 'Magnetic Resonance Imaging', got '{result}'"
    
    def test_patient_risk_level(self):
        result = patient_risk_level()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "High risk", f"Expected 'High risk', got '{result}'"
    
    def test_image_resolution_classification(self):
        result = image_resolution_classification()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Medium Resolution", f"Expected 'Medium Resolution', got '{result}'"
    
    def test_determine_contrast_type(self):
        result = determine_contrast_type()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Standard contrast", f"Expected 'Standard contrast', got '{result}'"
    
    def test_scan_time_warning(self):
        result = scan_time_warning()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Optimal scan", f"Expected 'Optimal scan', got '{result}'"
    
    def test_detect_motion_artifacts(self):
        result = detect_motion_artifacts()
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        assert result == "Moderate artifact", f"Expected 'Moderate artifact', got '{result}'"
    

if __name__ == "__main__":
    pytest.main([__file__, "-v"])