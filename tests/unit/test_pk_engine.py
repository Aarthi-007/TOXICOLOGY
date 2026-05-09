"""Tests for pharmacokinetics engine."""

import pytest
from toxicology_modeler.pharmacokinetics.engine import PharmacokineticModel
from toxicology_modeler.core.exceptions import DrugNotFoundError


class TestPharmacokineticModel:
    """Test PharmacokineticModel."""

    def test_initialization(self):
        """Test model initialization."""
        model = PharmacokineticModel("morphine")
        assert model.drug_name == "morphine"
        assert model.half_life == 3

    def test_invalid_drug(self):
        """Test initialization with invalid drug."""
        with pytest.raises(DrugNotFoundError):
            PharmacokineticModel("unknown_drug")

    def test_pmr_correction_peripheral(self):
        """Test PMR correction for peripheral sample."""
        model = PharmacokineticModel("morphine")
        result = model.apply_pmr_correction(1.0, "peripheral", 0.85)
        assert result == 1.0

    def test_pmr_correction_central(self):
        """Test PMR correction for central sample."""
        model = PharmacokineticModel("morphine")
        result = model.apply_pmr_correction(1.0, "central", 0.85)
        assert result == 0.85

    def test_concentration_at_time_first_order(self):
        """Test concentration decay for first-order drug."""
        model = PharmacokineticModel("morphine")
        c0 = 1.0
        hours = 3  # One half-life
        result = model.concentration_at_time(c0, hours)
        assert 0.49 < result < 0.51  # ~0.5

    def test_concentration_at_time_zero_order(self):
        """Test concentration decay for zero-order drug."""
        model = PharmacokineticModel("ethanol")
        c0 = 1000
        hours = 1
        result = model.concentration_at_time(c0, hours)
        assert result < c0

    def test_estimate_initial_concentration(self):
        """Test backwards calculation of initial concentration."""
        model = PharmacokineticModel("morphine")
        measured = 0.5
        hours = 3  # One half-life
        result = model.estimate_initial_concentration(measured, hours)
        assert 0.99 < result < 1.01  # ~1.0

    def test_classify_toxicity(self):
        """Test toxicity classification."""
        model = PharmacokineticModel("morphine")
        
        assert model.classify_toxicity(0.05) == "THERAPEUTIC"
        assert model.classify_toxicity(0.2) == "TOXIC"
        assert model.classify_toxicity(0.6) == "LETHAL"
        assert model.classify_toxicity(0.001) == "SUBTHERAPEUTIC"

    def test_stochastic_dose_range(self):
        """Test stochastic dose range estimation."""
        model = PharmacokineticModel("morphine")
        min_dose, mean_dose, max_dose = model.stochastic_dose_range(
            concentration=0.22,
            weight_kg=70,
            hours=4
        )
        assert min_dose <= mean_dose <= max_dose