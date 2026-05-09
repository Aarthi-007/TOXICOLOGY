"""Tests for timeline modeling."""

import pytest
from toxicology_modeler.timeline.modeler import TimelineModeler
from toxicology_modeler.core.models import Patient, ToxicologyInput


class TestTimelineModeler:
    """Test TimelineModeler."""

    @pytest.fixture
    def modeler(self):
        """Create modeler instance for testing."""
        patient = Patient(weight_kg=70, age=32, sex="female")
        tox = ToxicologyInput(
            drug_name="morphine",
            measured_concentration_mg_per_l=0.22,
            estimated_hours_since_death=4,
            sample_site="central",
            pmr_factor=0.82,
        )
        return TimelineModeler(patient, tox)

    def test_estimate_timeline(self, modeler):
        """Test timeline estimation."""
        result = modeler.estimate_timeline()
        assert result["drug"] == "morphine"
        assert result["measured_concentration"] == 0.22
        assert len(result["scenarios"]) == 48

    def test_most_plausible_scenario(self, modeler):
        """Test plausible scenario selection."""
        scenario = modeler.most_plausible_scenario()
        assert scenario is not None
        assert scenario.hours_before_death > 0
        assert scenario.estimated_dose_mg > 0

    def test_get_all_scenarios(self, modeler):
        """Test retrieving all scenarios."""
        scenarios = modeler.get_all_scenarios()
        assert len(scenarios) == 48
        assert all(s.hours_before_death > 0 for s in scenarios)