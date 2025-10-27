import logging
from logging.handlers import RotatingFileHandler
import os
import json

LOG_FILE = os.environ.get("LOG_FILE", "agent.log")

def setup_logger(name="agent", level="INFO"):
    level = getattr(logging, level.upper(), logging.INFO)
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid adding multiple handlers if logger already exists
    if logger.handlers:
        return logger

    # Console Handler
    ch = logging.StreamHandler()
    ch.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
    logger.addHandler(ch)

    # Rotating File Handler
    fh = RotatingFileHandler(LOG_FILE, maxBytes=5_000_000, backupCount=3, encoding='utf-8')
    fh.setFormatter(logging.Formatter('{"timestamp":"%(asctime)s","level":"%(levelname)s","message":"%(message)s"}'))
    logger.addHandler(fh)

    # Add structured LLM logging method
    def log_llm(query, action, model, level="INFO"):
        log_entry = json.dumps({
            "timestamp": logging.Formatter.formatTime(logging.Formatter(), None),
            "level": level.upper(),
            "query": query,
            "action": action,
            "model": model
        })
        if level.upper() == "DEBUG":
            logger.debug(log_entry)
        elif level.upper() == "WARNING":
            logger.warning(log_entry)
        elif level.upper() == "ERROR":
            logger.error(log_entry)
        else:
            logger.info(log_entry)

    # Attach method to logger object
    logger.log_llm = log_llm

    return logger

def delete_log_file():
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)

def clear_log():
    with open(LOG_FILE, "w"):
        pass
