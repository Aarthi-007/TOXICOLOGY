# Toxicology Timeline Modeler

Advanced forensic pharmacokinetics engine for timeline estimation and dose reconstruction.

## Features

✓ First-order elimination modeling  
✓ Zero-order ethanol/Widmark modeling  
✓ Reverse dose reconstruction  
✓ Timeline estimation  
✓ Postmortem redistribution (PMR) correction  
✓ Sensitivity analysis  
✓ Confidence interval estimation  
✓ Concentration-time curve generation  
✓ Toxicological classification  
✓ Explainable forensic reporting  
✓ Multiple drug support  
✓ Stochastic min/mean/max estimation  

## Installation

```bash
pip install -e .
```

## Quick Start

```python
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

# Generate report
print(reporter.generate_report())
```

## Supported Drugs

- Diazepam
- Ethanol
- Morphine
- Acetaminophen

## Core Equations

### First-order elimination
```
C(t) = C0 * e^(-k*t)
```

### Half-life relation
```
k = ln(2)/HL
```

### Dose reconstruction
```
Dose = (C * Vd * BW) / (F * e^(-k*t))
```

### Widmark ethanol model
```
C_initial = C_pm + beta*t
```

## Documentation

See `docs/` directory for detailed documentation.

## Testing

```bash
pytest
pytest --cov=src/toxicology_modeler
```

## License

MIT License - See LICENSE file

## Disclaimer

**Educational/research prototype only. Not approved for medical or legal use.**

## Author

ChatGPT Advanced MVP Generator