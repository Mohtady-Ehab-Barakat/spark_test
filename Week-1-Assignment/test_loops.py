"""
Run with: pytest test_while_loops.py -v
"""

import pytest
from loops import (
    print_scan_timer,
    find_first_abnormal,
    reduce_motion_artifacts,
    print_patient_info
)


class TestWhileLoops:
    
    def test_print_scan_timer(self):
        result = print_scan_timer(3)
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [
            "Scanning... 3 minutes remaining",
            "Scanning... 2 minutes remaining",
            "Scanning... 1 minutes remaining",
            "Scan complete!"
        ]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_find_first_abnormal(self):
        result = find_first_abnormal()
        assert isinstance(result, float), f"Expected float, got {type(result)}"
        assert result == 4.1, f"Expected 4.1, got {result}"
    
    def test_reduce_motion_artifacts(self):
        result = reduce_motion_artifacts()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = [5, 4, 3, 2, 1]
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_print_patient_info(self):
        result = print_patient_info()
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        expected = ["ID: 101", "Name: Alice", "Age: 45", "Modality: MRI"]
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])