import logging
from app.config import settings


root_logger = logging.getLogger()
root_logger.setLevel(settings.log_level)

file_handler = logging.FileHandler("notification.log", 'a')
file_format = logging.Formatter("%(asctime)s - %(levelname)s - %(filename)s - %(message)s")
file_handler.setFormatter(file_format)
root_logger.addHandler(file_handler)

stream_handler = logging.StreamHandler()
stream_format = logging.Formatter("%(asctime)s - %(lineno)d - %(levelname)s - %(message)s")
stream_handler.setFormatter(stream_format)
root_logger.addHandler(stream_handler)

