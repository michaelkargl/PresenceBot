from logging import Logger


class ILoggerFactory:
    def create(self, logger_name: str) -> Logger:
        pass