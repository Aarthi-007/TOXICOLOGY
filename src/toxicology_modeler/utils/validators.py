"""Input validation utilities."""

from toxicology_modeler.core.exceptions import InvalidParameterError


def validate_concentration(concentration: float, drug_name: str) -> bool:
    """
    Validate concentration value.
    
    Args:
        concentration: Concentration value (mg/L)
        drug_name: Name of drug (for range context)
        
    Returns:
        True if valid
        
    Raises:
        InvalidParameterError: If validation fails
    """
    if concentration < 0:
        raise InvalidParameterError("Concentration cannot be negative")
    return True


def validate_time(hours: float) -> bool:
    """
    Validate time value.
    
    Args:
        hours: Time in hours
        
    Returns:
        True if valid
        
    Raises:
        InvalidParameterError: If validation fails
    """
    if hours <= 0:
        raise InvalidParameterError("Time must be positive")
    if hours > 240:  # 10 days
        raise InvalidParameterError("Time value seems unrealistic (>10 days)")
    return True