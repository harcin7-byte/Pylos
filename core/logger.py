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


def log_user(text):
    logger.info(f"USER : {text}")

def log_intent(intent):
    logger.info(f"INTENT : {intent}")

def log_action(action):
    logger.info(f"ACTION : {action}")

def log_skill(skill):
    logger.info(f"SKILL : {skill}")


def log_response(text):
    logger.info(f"RESPONSE : {text}")