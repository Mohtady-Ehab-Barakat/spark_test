"""
Run with: pytest test_find_cancerous_cell.py -v
"""

import pytest
from find_cancerous_cell import find_cancerous_cell


class TestFindCancerousCell:
    
    def test_cancerous_in_middle(self):
        """Test with cancerous cell in the middle"""
        result = find_cancerous_cell(["normal", "cancerous", "normal"])
        expected = 1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_cancerous_with_none_before(self):
        """Test with None values before cancerous cell"""
        result = find_cancerous_cell(["normal", None, "cancerous", "normal"])
        expected = 2
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_cancerous_after_multiple_nones(self):
        """Test with multiple None values before cancerous cell"""
        result = find_cancerous_cell([None, None, "cancerous"])
        expected = 2
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_no_cancerous_all_normal(self):
        """Test with all normal cells (no cancerous)"""
        result = find_cancerous_cell(["normal", "normal", "normal"])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_no_cancerous_all_none(self):
        """Test with all None values"""
        result = find_cancerous_cell([None, None, None])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_empty_list(self):
        """Test with empty list"""
        result = find_cancerous_cell([])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_cancerous_at_start(self):
        """Test with cancerous cell at first position"""
        result = find_cancerous_cell(["cancerous", "normal", "normal"])
        expected = 0
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_cancerous_at_end(self):
        """Test with cancerous cell at last position"""
        result = find_cancerous_cell(["normal", "normal", "cancerous"])
        expected = 2
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_multiple_cancerous_returns_first(self):
        """Test that function returns FIRST cancerous cell (tests break)"""
        result = find_cancerous_cell(["normal", "cancerous", "cancerous"])
        expected = 1
        assert result == expected, f"Expected {expected} (first cancerous), got {result}"
    
    def test_cancerous_after_none_at_start(self):
        """Test with None at start, then cancerous"""
        result = find_cancerous_cell([None, "cancerous", "normal"])
        expected = 1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_mixed_none_and_normal_no_cancerous(self):
        """Test with mix of None and normal, no cancerous"""
        result = find_cancerous_cell([None, "normal", None, "normal", None])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_cancerous(self):
        """Test with single cancerous cell"""
        result = find_cancerous_cell(["cancerous"])
        expected = 0
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_normal(self):
        """Test with single normal cell"""
        result = find_cancerous_cell(["normal"])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_none(self):
        """Test with single None value"""
        result = find_cancerous_cell([None])
        expected = -1
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_long_list_cancerous_near_end(self):
        """Test with long list, cancerous near end"""
        cells = ["normal"] * 10 + [None] * 5 + ["cancerous"] + ["normal"] * 5
        result = find_cancerous_cell(cells)
        expected = 15
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_alternating_none_and_normal(self):
        """Test with alternating None and normal, then cancerous"""
        result = find_cancerous_cell([None, "normal", None, "normal", "cancerous"])
        expected = 4
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_stops_at_first_cancerous(self):
        """Test that loop breaks at first cancerous (doesn't check rest)"""
        result = find_cancerous_cell(["normal", "normal", "cancerous", "cancerous", "cancerous"])
        expected = 2
        assert result == expected, f"Expected {expected} (should stop at first), got {result}"
    
    def test_return_type(self):
        """Test that function returns an integer"""
        result = find_cancerous_cell(["normal", "cancerous"])
        assert isinstance(result, int), f"Expected int, got {type(result)}"
    
    def test_consecutive_nones_before_cancerous(self):
        """Test with many consecutive None values before cancerous"""
        result = find_cancerous_cell([None, None, None, None, None, "cancerous"])
        expected = 5
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_pattern_none_normal_cancerous(self):
        """Test specific pattern: None, normal, cancerous"""
        result = find_cancerous_cell([None, "normal", "cancerous"])
        expected = 2
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])