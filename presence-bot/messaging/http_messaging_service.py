from logging import Logger
from messaging.messaging_service import IMessagingService
from settings.api_settings import IMessengerApiSettings
import requests


class HttpMessagingService(IMessagingService[str]):
    _settings: IMessengerApiSettings
    _logger: Logger

    def __init__(self, settings: IMessengerApiSettings, logger: Logger):
        self._logger = logger
        self._settings = settings

    def sendStatus(self, value: str):
        url = self._settings.messenger_api_method_send_message
        self._logger.debug('Posting value %s to: %s', value, url);
        response = requests.post(url=url, data=value, headers={"Content-Type": "text/plain"})
        self._logger.debug('Received response: %s', response.text)
