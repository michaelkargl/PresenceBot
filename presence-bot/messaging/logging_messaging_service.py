from logging import Logger
from messaging.messaging_service import IMessagingService

class LoggingMessagingService(IMessagingService[str]):
    _logger: Logger

    def __init__(self, logger: Logger):
        self._logger = logger

    def sendStatus(self, value: str):
        self._logger.info('Pretending to send message: %s', value)