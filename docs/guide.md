# User Guide

## Installation

```bash
# Clone repository
git clone https://github.com/Aarthi-007/TOXICOLOGY.git
cd TOXICOLOGY

# Install in development mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"
```

## Basic Usage

### Step 1: Import Required Classes

```python
from toxicology_modeler import Patient, ToxicologyInput, TimelineModeler
from toxicology_modeler.timeline.reporter import ForensicReporter
```

### Step 2: Create Patient Data

```python
patient = Patient(
    weight_kg=70,      # Patient weight in kg
    age=32,            # Patient age
    sex="female"       # Sex (male, female, other)
)
```

### Step 3: Create Toxicology Input

```python
tox = ToxicologyInput(
    drug_name="morphine",                    # Drug from database
    measured_concentration_mg_per_l=0.22,   # Lab result
    estimated_hours_since_death=4,          # Post-mortem interval
    sample_site="central",                  # central or peripheral
    pmr_factor=0.82                         # PMR correction (0.7-1.0)
)
```

### Step 4: Perform Analysis

```python
modeler = TimelineModeler(patient, tox)
reporter = ForensicReporter(modeler)

# Generate human-readable report
print(reporter.generate_report())

# Get most plausible scenario
scenario = modeler.most_plausible_scenario()
print(f"Likely ingestion: {scenario.hours_before_death} hours before death")
print(f"Estimated dose: {scenario.estimated_dose_mg} mg")
```

## Advanced Usage

### Generate Concentration Decay Curve

```python
from toxicology_modeler.analysis.curves import generate_concentration_curve

best = modeler.most_plausible_scenario()
curve = generate_concentration_curve(
    "morphine",
    best.estimated_initial_concentration,
    hours=24
)

for hour, concentration in curve:
    print(f"Hour {hour}: {concentration} mg/L")
```

### Sensitivity Analysis

```python
from toxicology_modeler.analysis.sensitivity import run_sensitivity_analysis

plausible = modeler.most_plausible_scenario()
results = run_sensitivity_analysis(modeler, plausible.hours_before_death, window=2)

for result in results:
    print(f"Time: {result['time_hr']} hr | Mean Dose: {result['dose_mean']} mg")
```

### Get All Scenarios

```python
all_scenarios = modeler.get_all_scenarios()

for scenario in all_scenarios:
    print(
        f"{scenario.hours_before_death:2d}h: "
        f"{scenario.estimated_dose_mg:8.2f} mg "
        f"({scenario.classification})"
    )
```

## Parameter Reference

### Patient
- `weight_kg` (float): Body weight in kilograms
- `age` (int): Age in years
- `sex` (str): "male", "female", or "other"

### ToxicologyInput
- `drug_name` (str): Name of drug (see supported drugs)
- `measured_concentration_mg_per_l` (float): Laboratory result
- `estimated_hours_since_death` (float): Post-mortem interval
- `sample_site` (str): "central" or "peripheral"
- `pmr_factor` (float): PMR correction (0.0-1.0)

### DoseEstimate
- `hours_before_death`: Estimated time of ingestion
- `estimated_initial_concentration`: Concentration at ingestion
- `estimated_dose_mg`: Mean estimated dose
- `dose_min_mg`: Minimum dose (low estimate)
- `dose_max_mg`: Maximum dose (high estimate)
- `confidence_interval_percent`: Width of uncertainty range
- `classification`: Toxicological classification

## Troubleshooting

### Invalid Drug
```python
DrugNotFoundError: Drug 'unknown' not found in database
```

Solution: Use a supported drug name (diazepam, ethanol, morphine, acetaminophen)

### Invalid Patient Data
```python
ValueError: Weight must be positive
```

Solution: Ensure weight > 0, age > 0, sex is valid

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/toxicology_modeler

# Run specific test
pytest tests/unit/test_models.py::TestPatient
```