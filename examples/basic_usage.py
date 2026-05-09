"""Basic usage example of toxicology timeline modeler."""

from toxicology_modeler import Patient, ToxicologyInput, TimelineModeler
from toxicology_modeler.timeline.reporter import ForensicReporter

# Create patient
patient = Patient(weight_kg=70, age=32, sex="female")

# Create toxicology input
tox = ToxicologyInput(
    drug_name="morphine",
    measured_concentration_mg_per_l=0.22,
    estimated_hours_since_death=4,
    sample_site="central",
    pmr_factor=0.82,
)

# Perform analysis
modeler = TimelineModeler(patient, tox)
reporter = ForensicReporter(modeler)

# Generate and print report
print(reporter.generate_report())

# Get plausible scenario
scenario = modeler.most_plausible_scenario()
print(f"\nMost plausible scenario: {scenario.hours_before_death} hours before death")
print(f"Estimated dose: {scenario.estimated_dose_mg} mg")