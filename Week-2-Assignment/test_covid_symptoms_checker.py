"""
Run with: pytest test_covid_symptoms_checker.py -v
"""

import pytest
from covid_symptoms_checker import covid_symptoms_checker


class TestCovidSymptomsChecker:
    
    def test_two_symptoms_likely(self):
        """Test with exactly two COVID symptoms"""
        result = covid_symptoms_checker(["fever", "cough"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_three_symptoms_likely(self):
        """Test with three COVID symptoms"""
        result = covid_symptoms_checker(["fever", "cough", "fatigue"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_all_five_symptoms_likely(self):
        """Test with all five COVID symptoms"""
        result = covid_symptoms_checker(["fever", "cough", "fatigue", "loss of taste", "difficulty breathing"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_one_symptom_unlikely(self):
        """Test with only one COVID symptom"""
        result = covid_symptoms_checker(["fever"])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_no_symptoms_unlikely(self):
        """Test with no symptoms (empty list)"""
        result = covid_symptoms_checker([])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_non_covid_symptoms_unlikely(self):
        """Test with symptoms not in COVID list"""
        result = covid_symptoms_checker(["headache", "nausea", "dizziness"])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_mixed_one_covid_symptom_unlikely(self):
        """Test with one COVID symptom and other symptoms"""
        result = covid_symptoms_checker(["headache", "fever", "nausea"])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_mixed_two_covid_symptoms_likely(self):
        """Test with two COVID symptoms and other symptoms"""
        result = covid_symptoms_checker(["headache", "fever", "cough", "nausea"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_loss_of_taste_and_breathing(self):
        """Test with loss of taste and difficulty breathing"""
        result = covid_symptoms_checker(["loss of taste", "difficulty breathing"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_fatigue_and_cough(self):
        """Test with fatigue and cough"""
        result = covid_symptoms_checker(["fatigue", "cough"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_four_symptoms_likely(self):
        """Test with four COVID symptoms"""
        result = covid_symptoms_checker(["fever", "cough", "fatigue", "loss of taste"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_case_sensitivity_exact_match(self):
        """Test with exact lowercase match (standard case)"""
        result = covid_symptoms_checker(["fever", "cough"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_duplicate_symptoms(self):
        """Test with duplicate COVID symptoms (should still count correctly)"""
        result = covid_symptoms_checker(["fever", "fever", "cough"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"
    
    def test_only_loss_of_taste(self):
        """Test with only loss of taste symptom"""
        result = covid_symptoms_checker(["loss of taste"])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_only_difficulty_breathing(self):
        """Test with only difficulty breathing symptom"""
        result = covid_symptoms_checker(["difficulty breathing"])
        assert result == "Unlikely COVID", f"Expected 'Unlikely COVID', got '{result}'"
    
    def test_return_type(self):
        """Test that function returns a string"""
        result = covid_symptoms_checker(["fever", "cough"])
        assert isinstance(result, str), f"Expected str, got {type(result)}"
    
    def test_return_values_are_valid(self):
        """Test that function only returns valid responses"""
        valid_responses = ["Likely COVID", "Unlikely COVID"]
        result = covid_symptoms_checker(["fever"])
        assert result in valid_responses, f"Invalid response returned: '{result}'"
    
    def test_mixed_many_non_covid_two_covid(self):
        """Test with many non-COVID symptoms but two COVID symptoms"""
        result = covid_symptoms_checker(["headache", "nausea", "fever", "dizziness", "cough", "weakness"])
        assert result == "Likely COVID", f"Expected 'Likely COVID', got '{result}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])