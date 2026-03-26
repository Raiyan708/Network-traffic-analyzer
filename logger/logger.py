import logging


def setup_logger(log_file="network_traffic.log"):
    """
    Configure and return a logger instance

    :param log_file: File where logs will be stored
    """

    logger = logging.getLogger("NetworkAnalyzer")

    # Prevent duplicate handlers (VERY IMPORTANT)
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    # File handler (writes logs to file)
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)

    # Log format (timestamp + level + message)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(file_handler)

    return logger