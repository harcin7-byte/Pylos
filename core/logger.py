import logging

logger = logging.getLogger("Pylos")
console_handler = logging.StreamHandler()
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger.setLevel(logging.INFO)
console_handler.setLevel(logging.INFO)

console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
