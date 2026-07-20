class PylosError(Exception):
    pass


class ConfigurationError(PylosError):
    pass


class LLMError(PylosError):
    pass