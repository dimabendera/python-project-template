import os
import sys
import logging
from logging.handlers import RotatingFileHandler


def prepare_logger(name: str, log_path: str):
    log_manager = LogManager(name)
    log_manager.add_console_handler()
    log_manager.add_file_handler(log_path)
    logger = log_manager.get_logger()
    return logger


class LogManager:
    def __init__(self, logger_name, formatter_str: str = '[%(levelname)s] :: %(asctime)s :: %(message)s'):
        self.handlers = []
        self.logger_name = logger_name
        self.formatter = logging.Formatter(formatter_str)
        self.log_levels = {
            'debug': logging.DEBUG,
            'info': logging.INFO,
            'warning': logging.WARNING,
            'error': logging.ERROR
        }
        self.logger = None

    def add_console_handler(self, logging_level='info'):
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(self.formatter)
        console_handler.setLevel(self.log_levels[logging_level])
        self.handlers.append(console_handler)

    def add_file_handler(self, log_path, max_bytes=1024**3, backup_count=1, logging_level='info'):
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        file_handler = logging.handlers.RotatingFileHandler(log_path, maxBytes=max_bytes, backupCount=backup_count)
        file_handler.setFormatter(self.formatter)
        file_handler.setLevel(self.log_levels[logging_level])
        self.handlers.append(file_handler)

    def get_logger(self):
        if self.logger is None:
            self.logger = logging.getLogger(self.logger_name)
            self.logger.propagate = False
            self.logger.setLevel(logging.DEBUG)
            for handler in self.handlers:
                self.logger.addHandler(handler)

        return self.logger
