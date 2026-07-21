from core.exceptions import ConfigurationError
from config import settings
from core.app import PylosApp

try:
    settings.validate()
    app = PylosApp()
    app.run()

except ConfigurationError as e:
    print()
    print("Configuration Error")
    print("-------------------")
    print(e)