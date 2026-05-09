"""Forensic case study example."""

from toxicology_modeler import Patient, ToxicologyInput, TimelineModeler
from toxicology_modeler.timeline.reporter import ForensicReporter
from toxicology_modeler.analysis.curves import generate_concentration_curve
import json

# Case: 45-year-old male found with elevated morphine levels
patient = Patient(weight_kg=85, age=45, sex="male")

tox = ToxicologyInput(
    drug_name="morphine",
    measured_concentration_mg_per_l=0.35,
    estimated_hours_since_death=6,
    sample_site="central",
    pmr_factor=0.80,
)

# Perform analysis
modeler = TimelineModeler(patient, tox)
reporter = ForensicReporter(modeler)

# Generate reports
print(reporter.generate_report())
print("\n" + "="*60)
print("JSON Report")
print("="*60)
print(json.dumps(reporter.generate_json_report(), indent=2))

# Generate concentration curve
best = modeler.most_plausible_scenario()
curve = generate_concentration_curve(tox.drug_name, best.estimated_initial_concentration, hours=12)

print("\n" + "="*60)
print("Concentration Decay Curve")
print("="*60)
for hour, conc in curve:
    print(f"Hour {hour:02d}: {conc} mg/L")