""" Pylos Custom Exceptions
Every exception inside the project should inherit
from PylosError.
This makes debugging easier and avoids generic
Python exceptions everywhere.
"""

class PylosError(Exception):
    """Base class for all Pylos exceptions."""
    pass

class ConfigurationError(PylosError):
    """Configuration (.env) related errors."""
    pass

class ProviderError(PylosError):
    """LLM Provider errors."""
    pass

class ParserError(PylosError):
    """Parser related errors."""
    pass

class PlannerError(PylosError):
    """Planner related errors."""
    pass

class SkillError(PylosError):
    """Skill execution errors."""
    pass

class MemoryError(PylosError):
    """Memory related errors."""
    pass

class RouterError(PylosError):
    """Router related errors."""
    pass

class ExecutorError(PylosError):
    """Executor related errors."""
    pass

class ProviderError(Exception):
    """Raised when an LLM provider cannot be initialized."""
    pass