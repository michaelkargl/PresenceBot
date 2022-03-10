from logging import Logger
import logging
from logger.logger_configurator import ILoggerConfigurator
from exceptions.inconsistent_builder_state import InconsistentBuilderStateException;

class ILoggerBuilder:
    def reset(self, logger_name: str) -> None: pass;
    def is_reset(self) -> bool: pass;
    def build(self) -> Logger: pass;
    def configure_stdout(self) -> None: pass;

class LoggerBuilder(ILoggerBuilder):
    _logger_context_name: str = None;
    _stdout_configurator: ILoggerConfigurator = None;
    _logger: Logger = None;

    def __init__(self, stdout_configurator: ILoggerConfigurator) -> None:
        super().__init__();
        self._stdout_configurator = stdout_configurator;

    def _cleanup(self):
        self._logger = None;

    def is_reset(self) -> bool:
        return self._logger != None;

    def reset(self, logger_name: str) -> None:
        self._logger = logging.getLogger(logger_name);
    
    def configure_stdout(self):
        if not self.is_reset():
            raise InconsistentBuilderStateException();
        self._stdout_configurator.configure(self._logger);
    
    def build(self) -> Logger:
        try:
            return self._logger;
        finally:
            self._cleanup();

        
        