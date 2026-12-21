"""Evidence-linked claim validation, with no network or third-party dependencies."""
from .validator import ValidationError, evaluate

__all__ = ["ValidationError", "evaluate"]
__version__ = "0.2.0"
