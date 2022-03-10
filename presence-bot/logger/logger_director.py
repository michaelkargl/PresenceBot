from logging import Logger;
from logger.logger_builder import ILoggerBuilder

class ILoggerDirector:
    def construct_logger(logger_context: str) -> Logger: pass;

class LoggerDirector(ILoggerDirector):
    _logger_builder: ILoggerBuilder = None;

    def __init__(self, logger_builder: ILoggerBuilder) -> None:
        super().__init__();
        self._logger_builder = logger_builder;

    def construct_logger(self, logger_context: str) -> Logger:
        self._logger_builder.reset(logger_context);
        self._logger_builder.configure_stdout();
        return self._logger_builder.build();