"""Data structures for the toxicology modeler."""

from dataclasses import dataclass
from typing import Tuple, Optional


@dataclass
class Patient:
    """Patient demographic and anthropometric data."""
    weight_kg: float
    age: int
    sex: str
    
    def __post_init__(self):
        """Validate patient data."""
        if self.weight_kg <= 0:
            raise ValueError("Weight must be positive")
        if self.age <= 0:
            raise ValueError("Age must be positive")
        if self.sex not in ("male", "female", "other"):
            raise ValueError("Sex must be male, female, or other")


@dataclass
class ToxicologyInput:
    """Toxicology sample and measurement data."""
    drug_name: str
    measured_concentration_mg_per_l: float
    estimated_hours_since_death: float
    sample_site: str = "peripheral"
    pmr_factor: float = 0.85
    
    def __post_init__(self):
        """Validate toxicology input data."""
        if self.measured_concentration_mg_per_l < 0:
            raise ValueError("Concentration cannot be negative")
        if self.estimated_hours_since_death <= 0:
            raise ValueError("Hours since death must be positive")
        if not (0.0 <= self.pmr_factor <= 1.0):
            raise ValueError("PMR factor must be between 0 and 1")


@dataclass
class DoseEstimate:
    """Dose estimation result."""
    hours_before_death: int
    estimated_initial_concentration: float
    estimated_dose_mg: float
    dose_min_mg: float
    dose_max_mg: float
    confidence_interval_percent: float
    classification: str