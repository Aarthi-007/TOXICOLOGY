"""Sensitivity analysis demonstration."""

from toxicology_modeler import Patient, ToxicologyInput, TimelineModeler
from toxicology_modeler.analysis.sensitivity import run_sensitivity_analysis

# Create patient and toxicology data
patient = Patient(weight_kg=70, age=32, sex="female")

tox = ToxicologyInput(
    drug_name="diazepam",
    measured_concentration_mg_per_l=1.5,
    estimated_hours_since_death=24,
    sample_site="central",
    pmr_factor=0.85,
)

# Perform analysis
modeler = TimelineModeler(patient, tox)
plausible = modeler.most_plausible_scenario()

print(f"Most plausible ingestion time: {plausible.hours_before_death} hours before death")
print(f"Base estimated dose: {plausible.estimated_dose_mg} mg\n")

# Run sensitivity analysis
print("="*60)
print("SENSITIVITY ANALYSIS")
print("="*60)
print("Varying estimated time-before-death by ±2 hours\n")

sensitivity = run_sensitivity_analysis(modeler, plausible.hours_before_death, window=2)

for row in sensitivity:
    print(
        f"Time: {row['time_hr']:2d} hr | "
        f"Dose Mean: {row['dose_mean']:8.2f} mg | "
        f"Range: {row['dose_min']:8.2f} - {row['dose_max']:8.2f} mg"
    )