"""Pytest configuration and fixtures."""

import pytest
from toxicology_modeler.core.models import Patient, ToxicologyInput


@pytest.fixture
def sample_patient():
    """Create sample patient for testing."""
    return Patient(weight_kg=70, age=32, sex="female")


@pytest.fixture
def morphine_tox_input():
    """Create sample toxicology input for morphine."""
    return ToxicologyInput(
        drug_name="morphine",
        measured_concentration_mg_per_l=0.22,
        estimated_hours_since_death=4,
        sample_site="central",
        pmr_factor=0.82,
    )


@pytest.fixture
def ethanol_tox_input():
    """Create sample toxicology input for ethanol."""
    return ToxicologyInput(
        drug_name="ethanol",
        measured_concentration_mg_per_l=1500,
        estimated_hours_since_death=2,
        sample_site="peripheral",
        pmr_factor=0.85,
    )