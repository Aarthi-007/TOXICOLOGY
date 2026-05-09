"""Integration tests for full workflow."""

import pytest
from toxicology_modeler.core.models import Patient, ToxicologyInput
from toxicology_modeler.timeline.modeler import TimelineModeler
from toxicology_modeler.timeline.reporter import ForensicReporter
from toxicology_modeler.analysis.curves import generate_concentration_curve
from toxicology_modeler.analysis.sensitivity import run_sensitivity_analysis


class TestFullWorkflow:
    """Test complete analysis workflow."""

    def test_complete_analysis_workflow(self):
        """Test full workflow from input to report."""
        patient = Patient(weight_kg=70, age=32, sex="female")
        tox = ToxicologyInput(
            drug_name="morphine",
            measured_concentration_mg_per_l=0.22,
            estimated_hours_since_death=4,
            sample_site="central",
            pmr_factor=0.82,
        )

        modeler = TimelineModeler(patient, tox)
        reporter = ForensicReporter(modeler)

        # Generate report
        report = reporter.generate_report()
        assert "FORENSIC TOXICOLOGY" in report
        assert "morphine" in report

        # Generate JSON report
        json_report = reporter.generate_json_report()
        assert json_report["metadata"]["drug"] == "morphine"

        # Generate concentration curve
        best = modeler.most_plausible_scenario()
        curve = generate_concentration_curve(
            tox.drug_name,
            best.estimated_initial_concentration,
            hours=24,
        )
        assert len(curve) == 25

        # Run sensitivity analysis
        sensitivity = run_sensitivity_analysis(modeler, best.hours_before_death)
        assert len(sensitivity) > 0