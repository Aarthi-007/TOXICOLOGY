# Toxicology Timeline Modeler Documentation

## Overview

The Toxicology Timeline Modeler is an advanced forensic pharmacokinetics engine designed to estimate drug ingestion timelines from postmortem toxicology data.

## Key Capabilities

- **First-order Elimination Modeling**: Simulates standard first-order pharmacokinetic decay for most drugs
- **Zero-order Elimination**: Special handling for ethanol using Widmark model
- **Reverse Dose Reconstruction**: Calculates likely ingested doses from measured concentrations
- **Timeline Estimation**: Generates scenarios for different time-before-death windows
- **PMR Correction**: Applies postmortem redistribution corrections for central vs peripheral samples
- **Stochastic Analysis**: Provides confidence intervals and min/mean/max estimates
- **Sensitivity Analysis**: Tests robustness of estimates across parameter variations
- **Toxicological Classification**: Categorizes concentrations as subtherapeutic, therapeutic, toxic, or lethal

## Supported Drugs

- Diazepam (benzodiazepine)
- Ethanol (zero-order elimination)
- Morphine (opioid)
- Acetaminophen (analgesic)

## Core Mathematical Models

### First-Order Elimination

```
C(t) = C₀ × e^(-kt)
```

Where:
- C(t) = concentration at time t
- C₀ = initial concentration
- k = elimination rate constant
- t = time

### Half-Life Relationship

```
k = ln(2) / t₁/₂
```

### Dose Reconstruction

```
Dose = (C × Vd × BW) / F
```

Where:
- C = concentration
- Vd = volume of distribution
- BW = body weight
- F = bioavailability

## Project Structure

```
toxicology-timeline-modeler/
├── src/toxicology_modeler/
│   ├── core/           # Data models and exceptions
│   ├── pharmacokinetics/  # PK engine and drug database
│   ├── timeline/       # Timeline modeling and reporting
│   ├── analysis/       # Sensitivity analysis and curves
│   └── utils/          # Validation utilities
├── tests/              # Test suite
└── examples/           # Usage examples
```

## Installation

```bash
pip install -e .
```

## Quick Start

See [Guide](guide.md) for detailed usage instructions.

## Disclaimer

**Educational/research prototype only. Not approved for medical or legal use.**