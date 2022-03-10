from messaging.messaging_service import IMessagingService
from settings.api_settings import IMessengerApiSettings;
from http.client import HTTPConnection

class HttpMessagingService(IMessagingService[str]):
    _settings: IMessengerApiSettings;
    _http_connection: HTTPConnection;

    def __init__(self, http_connection: HTTPConnection, settings: IMessengerApiSettings):
        self._http_connection = http_connection;
        self._settings = settings;


    def sendStatus(self, value: str):
        self._http_connection.request(
            'POST', 
            self._settings.messenger_api_method_send_message,
            body=bytes(value, 'utf-8'),
            headers={
                "Content-Type": "text/plain"
            }
        );

        response = self._http_connection.getresponse();
        message = response.read().decode('utf-8');
        print(message);