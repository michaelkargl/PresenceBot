import sys;
import logging
from logging import Formatter, Logger, StreamHandler
from logger.logger_configurator import ILoggerConfigurator

class StdoutLoggerConfigurator(ILoggerConfigurator):
    _min_log_level: int = logging.NOTSET;

    def __init__(self, min_log_level: int) -> None:
        self._min_log_level = min_log_level;

    def _setup_stdout_log_handler(self, formatter: Formatter) -> StreamHandler:
        log_handler = logging.StreamHandler(sys.stdout);
        log_handler.setLevel(self._min_log_level);
        log_handler.setFormatter(formatter);
        return log_handler;
    

    def configure(self, logger: Logger):
        logger.setLevel(self._min_log_level);
        logger.addHandler(
            self._setup_stdout_log_handler(
                logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            )
        );