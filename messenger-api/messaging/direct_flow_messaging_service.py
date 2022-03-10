import requests
from settings.direct_message_settings import IDirectMessageSettings
from messaging.messaging_service import IMessagingService

class DirectFlowMessagingService(IMessagingService[str]):
    _settings: IDirectMessageSettings;
    
    def __init__(self, settings: IDirectMessageSettings):
        self._settings = settings;

    def send(self, payload: str):
        requests.post(
            self._settings.messageReceiver,
            data=payload,
            headers={
                "Content-Type": "application/json"
            }
        );