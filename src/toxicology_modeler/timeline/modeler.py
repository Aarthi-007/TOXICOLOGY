"""Timeline estimation and scenario analysis."""

from typing import Dict, List

from toxicology_modeler.core.models import Patient, ToxicologyInput, DoseEstimate
from toxicology_modeler.pharmacokinetics.engine import PharmacokineticModel
from toxicology_modeler.core.constants import DEFAULT_TIMELINE_RANGE


class TimelineModeler:
    """
    Estimates possible ingestion timelines from postmortem toxicology data.
    
    Generates scenarios for different times-before-death and scores them
    for plausibility based on pharmacokinetic logic and toxicological data.
    """

    def __init__(self, patient: Patient, tox_input: ToxicologyInput):
        """
        Initialize timeline modeler.
        
        Args:
            patient: Patient demographic data
            tox_input: Toxicology measurement and sample data
        """
        self.patient = patient
        self.tox_input = tox_input
        self.pk = PharmacokineticModel(tox_input.drug_name)

    def estimate_timeline(self) -> Dict:
        """
        Generate possible ingestion timeline scenarios.
        
        Tests a range of time-before-death values (1-48 hours) and estimates
        the dose required at each timepoint to match the measured concentration.
        
        Returns:
            Dictionary containing:
            - drug: Drug name
            - measured_concentration: Measured concentration (mg/L)
            - scenarios: List of DoseEstimate objects for each time point
        """
        measured = self.tox_input.measured_concentration_mg_per_l
        possible_scenarios = []

        for hours_before_death in range(1, DEFAULT_TIMELINE_RANGE + 1):
            corrected_conc = self.pk.apply_pmr_correction(
                measured,
                self.tox_input.sample_site,
                self.tox_input.pmr_factor,
            )

            estimated_initial_conc = self.pk.estimate_initial_concentration(
                corrected_conc,
                hours_before_death,
            )

            dose_min, dose_mean, dose_max = self.pk.stochastic_dose_range(
                corrected_conc,
                self.patient.weight_kg,
                hours_before_death,
            )

            ci = ((dose_max - dose_min) / dose_mean) * 100 if dose_mean > 0 else 0

            classification = self.pk.classify_toxicity(
                estimated_initial_conc
            )

            scenario = DoseEstimate(
                hours_before_death=hours_before_death,
                estimated_initial_concentration=round(estimated_initial_conc, 3),
                estimated_dose_mg=round(dose_mean, 2),
                dose_min_mg=round(dose_min, 2),
                dose_max_mg=round(dose_max, 2),
                confidence_interval_percent=round(ci, 2),
                classification=classification,
            )

            possible_scenarios.append(scenario)

        return {
            "drug": self.tox_input.drug_name,
            "measured_concentration": measured,
            "scenarios": possible_scenarios,
        }

    def most_plausible_scenario(self) -> DoseEstimate:
        """
        Find most plausible ingestion scenario.
        
        Uses heuristic scoring based on:
        - Toxicological classification (TOXIC/LETHAL preferred)
        - Dose magnitude (avoids unrealistic extreme doses)
        - Time window (prefers 1-12 hours before death)
        
        Returns:
            Most plausible DoseEstimate scenario
        """
        timeline = self.estimate_timeline()
        scenarios = timeline["scenarios"]

        best = None
        best_score = -999

        for s in scenarios:
            score = 0

            dose = s.estimated_dose_mg
            classification = s.classification

            if classification == "TOXIC":
                score += 10

            if classification == "LETHAL":
                score += 15

            # Penalize unrealistic huge doses
            if dose > 10000:
                score -= 20

            # Prefer more realistic windows
            if 1 <= s.hours_before_death <= 12:
                score += 5

            if score > best_score:
                best_score = score
                best = s

        return best

    def get_all_scenarios(self) -> List[DoseEstimate]:
        """
        Get all estimated scenarios.
        
        Returns:
            List of all DoseEstimate scenarios across time range
        """
        return self.estimate_timeline()["scenarios"]