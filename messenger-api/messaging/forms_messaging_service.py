import requests
from settings.forms_settings import IFormsSettings
from messaging.messaging_service import IMessagingService
from messaging.forms_message_builder import FormsMessageBuilder


class FormsMessagingService(IMessagingService[str]):
    _formsMessageBuilder: FormsMessageBuilder
    _settings: IFormsSettings = None;

    def __init__(self, settings: IFormsSettings, formsMessageBuilder: FormsMessageBuilder):
        self._settings = settings;
        self._formsMessageBuilder = formsMessageBuilder;

    def send(self, message: str):
        self._formsMessageBuilder.addAnswer(self._settings.formsQuesionId, message);

        payload = self._formsMessageBuilder.build();

        requests.post(
            self._settings.relayFormUrl,
            data=payload,
            headers={'Content-type': 'application/json'}
        );
 