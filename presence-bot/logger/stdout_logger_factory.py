from logging import Logger
from logger.logger_builder import ILoggerBuilder
from logger.logger_factory import ILoggerFactory


class StdoutLoggerFactory(ILoggerFactory):
    _logger_builder: ILoggerBuilder = None

    def __init__(self, logger_builder: ILoggerBuilder) -> None:
        super().__init__()
        self._logger_builder = logger_builder

    def create(self, logger_name: str) -> Logger:
        self._logger_builder.reset(logger_name)
        self._logger_builder.configure_stdout()
        return self._logger_builder.build()
