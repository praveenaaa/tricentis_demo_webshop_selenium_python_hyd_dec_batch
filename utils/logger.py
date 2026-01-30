import logging, os

def get_logger():
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger("AutomationLogger")
    logger.setLevel(logging.INFO)

    fh = logging.FileHandler("logs/test.log")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    fh.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(fh)

    return logger
