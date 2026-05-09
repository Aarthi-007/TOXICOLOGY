"""Tests for analysis module."""

import pytest
from toxicology_modeler.analysis.curves import generate_concentration_curve
from toxicology_modeler.analysis.sensitivity import run_sensitivity_analysis
from toxicology_modeler.timeline.modeler import TimelineModeler
from toxicology_modeler.core.models import Patient, ToxicologyInput


class TestConcentrationCurve:
    """Test concentration curve generation."""

    def test_generate_curve_first_order(self):
        """Test generating curve for first-order drug."""
        curve = generate_concentration_curve("morphine", 1.0, hours=6)
        assert len(curve) == 7
        assert curve[0] == (0, 1.0)
        assert curve[0][1] > curve[3][1]  # Decreasing

    def test_generate_curve_zero_order(self):
        """Test generating curve for zero-order drug."""
        curve = generate_concentration_curve("ethanol", 1000, hours=4)
        assert len(curve) == 5
        assert curve[0][1] > curve[-1][1]


class TestSensitivityAnalysis:
    """Test sensitivity analysis."""

    @pytest.fixture
    def modeler(self):
        """Create modeler instance for testing."""
        patient = Patient(weight_kg=70, age=32, sex="female")
        tox = ToxicologyInput(
            drug_name="morphine",
            measured_concentration_mg_per_l=0.22,
            estimated_hours_since_death=4,
        )
        return TimelineModeler(patient, tox)

    def test_sensitivity_analysis(self, modeler):
        """Test sensitivity analysis execution."""
        results = run_sensitivity_analysis(modeler, base_time=4, window=2)
        assert len(results) == 5
        assert all(r["dose_mean"] > 0 for r in results)