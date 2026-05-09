"""Application-wide constants."""

# Default time range for timeline estimation (hours)
DEFAULT_TIMELINE_RANGE = 48

# PMR (Postmortem Redistribution) correction ranges
PMR_DEFAULT_FACTOR = 0.85
PMR_MIN_FACTOR = 0.7
PMR_MAX_FACTOR = 1.0

# Common sample sites
SAMPLE_SITES = {
    "peripheral": 1.0,  # No correction
    "central": 1.2,     # Apply PMR correction
}

# Toxicological classifications
CLASSIFICATIONS = {
    "SUBTHERAPEUTIC": 0,
    "THERAPEUTIC": 1,
    "TOXIC": 2,
    "LETHAL": 3,
}

# Model type identifiers
MODEL_TYPE_FIRST_ORDER = "first_order"
MODEL_TYPE_ZERO_ORDER = "zero_order"