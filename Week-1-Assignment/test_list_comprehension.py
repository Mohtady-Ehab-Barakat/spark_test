"""
Run with: pytest test_list_comprehension.py -v
"""

import pytest
from list_comprehension import (
    generate_scan_ids,
    filter_scan_times,
    extract_patient_names,
    get_image_widths,
    classify_suv_values,
    generate_report_titles,
    filter_scan_durations,
    get_even_indexed_slices
)


class TestListComprehension:
    
    def test_generate_scan_ids(self):
        result = generate_scan_ids()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_filter_scan_times(self):
        result = filter_scan_times()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [12.8, 15.1]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_extract_patient_names(self):
        result = extract_patient_names()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["Alice", "Bob", "Charlie"]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_get_image_widths(self):
        result = get_image_widths()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [256, 512, 1024]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_classify_suv_values(self):
        result = classify_suv_values()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["low", "high", "low", "high", "high"]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_generate_report_titles(self):
        result = generate_report_titles()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["MRI Report", "CT Report", "X-ray Report"]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_filter_scan_durations(self):
        result = filter_scan_durations()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [20, 25, 30, 12, 15]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_get_even_indexed_slices(self):
        result = get_even_indexed_slices()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [1.5, 2.5, 5.0]
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])