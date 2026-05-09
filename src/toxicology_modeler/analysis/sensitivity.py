"""Sensitivity analysis for dose estimates."""

from typing import List, Dict

from toxicology_modeler.timeline.modeler import TimelineModeler


def run_sensitivity_analysis(
    modeler: TimelineModeler, 
    base_time: int,
    window: int = 2
) -> List[Dict]:
    """
    Perform sensitivity analysis on dose estimates.
    
    Varies the estimated time-before-death by ±window hours and
    recalculates dose estimates to assess robustness.
    
    Args:
        modeler: TimelineModeler instance
        base_time: Center time point (hours before death)
        window: Range of variation (±hours)
        
    Returns:
        List of sensitivity analysis results
    """
    results = []

    for t in range(base_time - window, base_time + window + 1):

        if t <= 0:
            continue

        corrected = modeler.pk.apply_pmr_correction(
            modeler.tox_input.measured_concentration_mg_per_l,
            modeler.tox_input.sample_site,
            modeler.tox_input.pmr_factor,
        )

        dose_min, dose_mean, dose_max = modeler.pk.stochastic_dose_range(
            corrected,
            modeler.patient.weight_kg,
            t,
        )

        results.append({
            "time_hr": t,
            "dose_mean": round(dose_mean, 2),
            "dose_min": round(dose_min, 2),
            "dose_max": round(dose_max, 2),
        })

    return results