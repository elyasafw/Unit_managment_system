import logging



logging.basicConfig(
    style="{",
    format="{asctime} | {levelname} | {message}",
    level=logging.INFO,
    handlers=[
        logging.FileHandler("system.log"),
        logging.StreamHandler()
        ]
    )


logger = logging.getLogger(__name__)