"""Pharmacokinetics modeling engine."""

import math
from typing import Tuple

from toxicology_modeler.core.exceptions import DrugNotFoundError
from toxicology_modeler.pharmacokinetics.database import DRUG_DATABASE


class PharmacokineticModel:
    """
    First-order and zero-order elimination pharmacokinetic model.
    
    Supports:
    - First-order elimination (most drugs)
    - Zero-order elimination (ethanol)
    - Postmortem redistribution correction
    - Dose reconstruction from concentration
    - Toxicological classification
    """

    def __init__(self, drug_name: str):
        """
        Initialize pharmacokinetic model for specified drug.
        
        Args:
            drug_name: Name of drug from DRUG_DATABASE
            
        Raises:
            DrugNotFoundError: If drug not in database
        """
        if drug_name not in DRUG_DATABASE:
            raise DrugNotFoundError(f"Drug '{drug_name}' not found in database")

        self.drug = DRUG_DATABASE[drug_name]
        self.drug_name = drug_name

        self.half_life = self.drug.get("half_life_hours", 1)
        self.vd = self.drug["volume_distribution_l_per_kg"]
        self.bioavailability = self.drug["bioavailability"]
        self.zero_order = self.drug.get("zero_order", False)

        self.k = math.log(2) / self.half_life if not self.zero_order else None

    def apply_pmr_correction(
        self, 
        concentration: float, 
        sample_site: str, 
        pmr_factor: float
    ) -> float:
        """
        Apply postmortem redistribution (PMR) correction.
        
        Peripheral samples don't need correction, but central samples do
        due to continued perfusion and concentration redistribution.
        
        Args:
            concentration: Measured concentration (mg/L)
            sample_site: "peripheral" or "central"
            pmr_factor: Correction factor (0.7-1.0)
            
        Returns:
            Corrected concentration
        """
        if sample_site == "peripheral":
            return concentration
        return concentration * pmr_factor

    def concentration_at_time(self, c0: float, hours: float) -> float:
        """
        Calculate concentration at given time using elimination kinetics.
        
        First-order: C(t) = C0 * e^(-k*t)
        Zero-order: C(t) = C0 - (rate * t)
        
        Args:
            c0: Initial concentration (mg/L)
            hours: Time elapsed (hours)
            
        Returns:
            Concentration at time t (mg/L)
        """
        if self.zero_order:
            rate = self.drug["elimination_rate_gdl_hr"]
            return max(0, c0 - (rate * hours))
        return c0 * math.exp(-self.k * hours)

    def estimate_initial_concentration(
        self, 
        measured_concentration: float, 
        hours_elapsed: float
    ) -> float:
        """
        Estimate concentration at time of ingestion (reverse calculation).
        
        Args:
            measured_concentration: Measured concentration (mg/L)
            hours_elapsed: Time from ingestion to measurement (hours)
            
        Returns:
            Estimated initial concentration (mg/L)
        """
        if self.zero_order:
            rate = self.drug["elimination_rate_gdl_hr"]
            return measured_concentration + (rate * hours_elapsed)
        return measured_concentration * math.exp(self.k * hours_elapsed)

    def estimate_dose_mg(
        self, 
        initial_concentration: float, 
        weight_kg: float
    ) -> float:
        """
        Estimate absorbed dose from initial concentration.
        
        Formula: Dose = (C * Vd * BW) / F
        
        Args:
            initial_concentration: Initial concentration (mg/L)
            weight_kg: Patient weight (kg)
            
        Returns:
            Estimated dose (mg)
        """
        if self.zero_order:
            vd_mean = (self.drug["vd_min"] + self.drug["vd_max"]) / 2
            bw_dl = weight_kg * 10
            return initial_concentration * vd_mean * bw_dl * 1000

        dose = (
            initial_concentration
            * self.vd
            * weight_kg
        ) / self.bioavailability

        return dose

    def stochastic_dose_range(
        self, 
        concentration: float, 
        weight_kg: float, 
        hours: float
    ) -> Tuple[float, float, float]:
        """
        Estimate dose range using stochastic variation of PK parameters.
        
        Uses min/mean/max values for half-life and volume of distribution
        to generate confidence bounds.
        
        Args:
            concentration: Measured concentration (mg/L)
            weight_kg: Patient weight (kg)
            hours: Hours since ingestion
            
        Returns:
            Tuple of (min_dose, mean_dose, max_dose)
        """
        if self.zero_order:
            vd_values = [
                self.drug["vd_min"],
                (self.drug["vd_min"] + self.drug["vd_max"]) / 2,
                self.drug["vd_max"]
            ]

            doses = []
            for vd in vd_values:
                initial = concentration + (self.drug["elimination_rate_gdl_hr"] * hours)
                bw_dl = weight_kg * 10
                doses.append(initial * vd * bw_dl * 1000)

            return min(doses), sum(doses)/len(doses), max(doses)

        hl_values = [
            self.drug["hl_max"],
            (self.drug["hl_min"] + self.drug["hl_max"]) / 2,
            self.drug["hl_min"]
        ]

        vd_values = [
            self.drug["vd_min"],
            (self.drug["vd_min"] + self.drug["vd_max"]) / 2,
            self.drug["vd_max"]
        ]

        doses = []

        for vd, hl in zip(vd_values, hl_values):
            k = math.log(2) / hl
            initial = concentration * math.exp(k * hours)
            dose = (initial * vd * weight_kg) / self.bioavailability
            doses.append(dose)

        return min(doses), sum(doses)/len(doses), max(doses)

    def classify_toxicity(self, concentration: float) -> str:
        """
        Classify toxicological significance of concentration.
        
        Args:
            concentration: Drug concentration (mg/L)
            
        Returns:
            Classification: "SUBTHERAPEUTIC", "THERAPEUTIC", "TOXIC", or "LETHAL"
        """
        therapeutic = self.drug["therapeutic_range_mg_per_l"]
        toxic = self.drug["toxic_range_mg_per_l"]
        lethal = self.drug["lethal_threshold_mg_per_l"]

        if concentration >= lethal:
            return "LETHAL"

        if toxic[0] <= concentration < toxic[1]:
            return "TOXIC"

        if therapeutic[0] <= concentration < therapeutic[1]:
            return "THERAPEUTIC"

        return "SUBTHERAPEUTIC"