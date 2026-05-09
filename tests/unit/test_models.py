"""Tests for data models."""

import pytest
from toxicology_modeler.core.models import Patient, ToxicologyInput


class TestPatient:
    """Test Patient model."""

    def test_valid_patient_creation(self):
        """Test creating valid patient."""
        patient = Patient(weight_kg=70, age=32, sex="female")
        assert patient.weight_kg == 70
        assert patient.age == 32
        assert patient.sex == "female"

    def test_invalid_weight(self):
        """Test patient with invalid weight."""
        with pytest.raises(ValueError):
            Patient(weight_kg=-10, age=32, sex="female")

    def test_invalid_age(self):
        """Test patient with invalid age."""
        with pytest.raises(ValueError):
            Patient(weight_kg=70, age=-5, sex="female")

    def test_invalid_sex(self):
        """Test patient with invalid sex."""
        with pytest.raises(ValueError):
            Patient(weight_kg=70, age=32, sex="unknown")


class TestToxicologyInput:
    """Test ToxicologyInput model."""

    def test_valid_tox_input(self):
        """Test creating valid toxicology input."""
        tox = ToxicologyInput(
            drug_name="morphine",
            measured_concentration_mg_per_l=0.22,
            estimated_hours_since_death=4,
        )
        assert tox.drug_name == "morphine"
        assert tox.measured_concentration_mg_per_l == 0.22

    def test_negative_concentration(self):
        """Test toxicology input with negative concentration."""
        with pytest.raises(ValueError):
            ToxicologyInput(
                drug_name="morphine",
                measured_concentration_mg_per_l=-0.5,
                estimated_hours_since_death=4,
            )

    def test_invalid_pmr_factor(self):
        """Test toxicology input with invalid PMR factor."""
        with pytest.raises(ValueError):
            ToxicologyInput(
                drug_name="morphine",
                measured_concentration_mg_per_l=0.22,
                estimated_hours_since_death=4,
                pmr_factor=1.5,
            )