"""Forensic toxicology report generation."""

from toxicology_modeler.timeline.modeler import TimelineModeler
from toxicology_modeler.core.models import Patient, ToxicologyInput


class ForensicReporter:
    """Generates human-readable forensic toxicology reports."""

    def __init__(self, modeler: TimelineModeler):
        """
        Initialize reporter with timeline modeler.
        
        Args:
            modeler: TimelineModeler instance with analyzed data
        """
        self.modeler = modeler

    def generate_report(self) -> str:
        """
        Generate comprehensive forensic toxicology report.
        
        Returns:
            Formatted human-readable report string
        """
        best = self.modeler.most_plausible_scenario()
        patient = self.modeler.patient
        tox = self.modeler.tox_input

        report = []

        report.append("=" * 60)
        report.append("FORENSIC TOXICOLOGY TIMELINE REPORT")
        report.append("=" * 60)
        report.append("")

        report.append(f"Drug: {tox.drug_name}")
        report.append(
            f"Measured concentration: {tox.measured_concentration_mg_per_l} mg/L"
        )
        report.append(f"Sample site: {tox.sample_site}")
        report.append(f"Patient weight: {patient.weight_kg} kg")
        report.append(f"Patient age: {patient.age}")
        report.append(f"Patient sex: {patient.sex}")
        report.append("")

        report.append("MOST PLAUSIBLE SCENARIO")
        report.append("-" * 40)

        report.append(
            f"Estimated ingestion time: ~{best.hours_before_death} hours before death"
        )

        report.append(
            f"Estimated peak concentration: {best.estimated_initial_concentration} mg/L"
        )

        report.append(
            f"Estimated dose: {best.estimated_dose_mg} mg"
        )

        report.append(
            f"Dose range: {best.dose_min_mg} mg - {best.dose_max_mg} mg"
        )

        report.append(
            f"Confidence interval width: {best.confidence_interval_percent}%"
        )

        report.append(
            f"Toxicological interpretation: {best.classification}"
        )

        report.append("")
        report.append("MODEL NOTES")
        report.append("-" * 40)

        report.append(
            "This estimate assumes first-order elimination kinetics and a one-compartment pharmacokinetic model."
        )

        report.append(
            "PMR correction, stochastic uncertainty estimation, and sensitivity-aware reconstruction are included."
        )

        report.append(
            "Chronic tolerance, liver dysfunction, co-ingestion, and delayed absorption are still simplified in this version."
        )

        report.append("")
        report.append("DISCLAIMER")
        report.append("-" * 40)
        report.append(
            "Educational/research prototype only. Not approved for medical or legal use."
        )

        report.append("")
        report.append("=" * 60)

        return "\n".join(report)

    def generate_json_report(self) -> dict:
        """
        Generate report as structured JSON data.
        
        Returns:
            Dictionary with all analysis data
        """
        best = self.modeler.most_plausible_scenario()
        patient = self.modeler.patient
        tox = self.modeler.tox_input

        return {
            "metadata": {
                "drug": tox.drug_name,
                "measured_concentration_mg_per_l": tox.measured_concentration_mg_per_l,
                "sample_site": tox.sample_site,
                "patient_weight_kg": patient.weight_kg,
                "patient_age": patient.age,
                "patient_sex": patient.sex,
            },
            "most_plausible_scenario": {
                "hours_before_death": best.hours_before_death,
                "estimated_initial_concentration": best.estimated_initial_concentration,
                "estimated_dose_mg": best.estimated_dose_mg,
                "dose_range": {
                    "min_mg": best.dose_min_mg,
                    "max_mg": best.dose_max_mg,
                },
                "confidence_interval_percent": best.confidence_interval_percent,
                "classification": best.classification,
            },
        }