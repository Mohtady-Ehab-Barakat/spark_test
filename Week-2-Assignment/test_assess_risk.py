"""
Run with: pytest test_assess_risk.py -v
"""

import pytest
from assess_risk import assess_risk


class TestAssessRisk:
    
    def test_high_risk_elderly_with_high_bp_and_cholesterol(self):
        """Test high risk: age > 60 with high BP and cholesterol"""
        result = assess_risk(65, 150, 250)
        assert result == "High Risk", f"Expected 'High Risk', got '{result}'"
    
    def test_high_risk_very_high_bp(self):
        """Test high risk: BP > 180"""
        result = assess_risk(70, 190, 220)
        assert result == "High Risk", f"Expected 'High Risk', got '{result}'"
    
    def test_high_risk_very_high_cholesterol(self):
        """Test high risk: cholesterol > 300"""
        result = assess_risk(55, 160, 310)
        assert result == "High Risk", f"Expected 'High Risk', got '{result}'"
    
    def test_high_risk_elderly_with_high_bp(self):
        """Test high risk: age > 60 with BP > 140"""
        result = assess_risk(62, 145, 200)
        assert result == "High Risk", f"Expected 'High Risk', got '{result}'"
    
    def test_high_risk_elderly_with_high_cholesterol(self):
        """Test high risk: age > 60 with cholesterol > 240"""
        result = assess_risk(65, 130, 250)
        assert result == "High Risk", f"Expected 'High Risk', got '{result}'"
    
    def test_moderate_risk_middle_age_with_elevated_bp(self):
        """Test moderate risk: age > 45 with elevated BP"""
        result = assess_risk(50, 145, 210)
        assert result == "Moderate Risk", f"Expected 'Moderate Risk', got '{result}'"
    
    def test_moderate_risk_middle_age_with_elevated_cholesterol(self):
        """Test moderate risk: age > 45 with elevated cholesterol"""
        result = assess_risk(48, 135, 205)
        assert result == "Moderate Risk", f"Expected 'Moderate Risk', got '{result}'"
    
    def test_moderate_risk_high_bp_young(self):
        """Test moderate risk: BP > 140 but young age"""
        result = assess_risk(40, 150, 200)
        assert result == "Moderate Risk", f"Expected 'Moderate Risk', got '{result}'"
    
    def test_moderate_risk_high_cholesterol_young(self):
        """Test moderate risk: cholesterol > 240 but young age"""
        result = assess_risk(35, 130, 245)
        assert result == "Moderate Risk", f"Expected 'Moderate Risk', got '{result}'"
    
    def test_low_risk_young_healthy(self):
        """Test low risk: young with normal values"""
        result = assess_risk(30, 120, 180)
        assert result == "Low Risk", f"Expected 'Low Risk', got '{result}'"
    
    def test_low_risk_very_young(self):
        """Test low risk: very young with good values"""
        result = assess_risk(25, 110, 170)
        assert result == "Low Risk", f"Expected 'Low Risk', got '{result}'"
    
    def test_low_risk_middle_age_normal_values(self):
        """Test low risk: middle age with normal values"""
        result = assess_risk(35, 125, 190)
        assert result == "Low Risk", f"Expected 'Low Risk', got '{result}'"
    
    def test_return_type(self):
        """Test that function returns a string"""
        result = assess_risk(30, 120, 180)
        assert isinstance(result, str), f"Expected str, got {type(result)}"
    
    def test_return_values_are_valid(self):
        """Test that function only returns valid risk levels"""
        valid_risks = ["High Risk", "Moderate Risk", "Low Risk"]
        result = assess_risk(50, 140, 200)
        assert result in valid_risks, f"Invalid risk level returned: '{result}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])