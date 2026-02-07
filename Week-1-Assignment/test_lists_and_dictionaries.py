"""
Run with: pytest test_lists_and_dictionaries.py -v
"""

import pytest
from lists_and_dictionaries import (
    create_modalities_list,
    get_first_two_times,
    update_scan_quality,
    get_patient_info,
    update_scan_parameters,
    create_image_metadata,
    create_patients_data
)


class TestListsAndDictionaries:
    
    def test_create_modalities_list(self):
        result = create_modalities_list()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["X-ray", "CT", "MRI", "Ultrasound", "PET"]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_get_first_two_times(self):
        result = get_first_two_times()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [12.5, 8.0]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_update_scan_quality(self):
        result = update_scan_quality()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["high", "medium", "high", "medium"]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_get_patient_info(self):
        result = get_patient_info()
        assert isinstance(result, dict), f"Expected dict, got {type(result)}"
        expected = {"ID": 101, "Name": "Alice", "Age": 45, "Modality": "MRI"}
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_update_scan_parameters(self):
        result = update_scan_parameters()
        assert isinstance(result, dict), f"Expected dict, got {type(result)}"
        expected = {"modality": "CT", "slice_thickness": 1.5, "contrast_used": True}
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_create_image_metadata(self):
        result = create_image_metadata()
        assert isinstance(result, dict), f"Expected dict, got {type(result)}"
        expected = {"resolution": "512x512", "scan_type": "MRI", "bit_depth": 16}
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_create_patients_data(self):
        result = create_patients_data()
        assert isinstance(result, dict), f"Expected dict, got {type(result)}"
        expected = {
            101: {"Name": "Alice", "Age": 45, "Scan_Type": "MRI"},
            102: {"Name": "Bob", "Age": 50, "Scan_Type": "CT"}
        }
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])