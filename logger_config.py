import logging



logger = logging.getLogger("unit_management")
logger.setLevel(logging.INFO)

logger.propagate = False

file_handler = logging.FileHandler("system.log", encoding="utf8")
file_handler.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    style="{",
    fmt="{asctime} | {levelname} | {message}",
    datefmt="%Y-%m-%d  %H:%M:%S",
    )

file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)


logger.addHandler(file_handler)
logger.addHandler(console_handler)