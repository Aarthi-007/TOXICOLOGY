"""Custom exceptions for the toxicology modeler."""


class DrugNotFoundError(Exception):
    """Raised when a drug is not found in the database."""
    pass


class InvalidParameterError(Exception):
    """Raised when invalid parameters are provided."""
    pass


class ConcentrationError(Exception):
    """Raised when concentration values are invalid."""
    pass