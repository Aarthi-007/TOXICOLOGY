"""Concentration-time curve generation."""

from typing import List, Tuple

from toxicology_modeler.pharmacokinetics.engine import PharmacokineticModel


def generate_concentration_curve(
    drug_name: str,
    initial_concentration: float,
    hours: int = 24,
) -> List[Tuple[int, float]]:
    """
    Generate concentration decay curve for a drug.
    
    Models the decline in plasma concentration over time following
    first-order or zero-order elimination kinetics.
    
    Args:
        drug_name: Drug name from database
        initial_concentration: Starting concentration (mg/L)
        hours: Time range for curve (default 24 hours)
        
    Returns:
        List of (hour, concentration) tuples
    """
    pk = PharmacokineticModel(drug_name)

    curve = []

    for h in range(hours + 1):
        conc = pk.concentration_at_time(initial_concentration, h)
        curve.append((h, round(conc, 4)))

    return curve