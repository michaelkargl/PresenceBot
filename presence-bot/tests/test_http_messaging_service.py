import unittest
from http.client import HTTPConnection
from unittest.mock import ANY, MagicMock, Mock
from messaging.http_messaging_service import HttpMessagingService
from settings.api_settings import IMessengerApiSettings;
from typing import Callable, List


class TestHttpMessagingService(unittest.TestCase):
    _messagingService: HttpMessagingService;
    _settings: IMessengerApiSettings;
    _http_connection: HTTPConnection;
    _mocked_get_request: Callable[[str, str], None];

    def test_http_messaging_service__calls_get_request(self):
        self._given_settings();
        self._given_http_connection();
        self._given_messaging_service();
        self._with_mocked_get_request();
        self._when_sending_value('unprocessed_value');
        self._then_request_issued();

    def test_http_messaging_service__calls_with_payload(self):
        self._given_settings();
        self._given_http_connection();
        self._given_messaging_service();
        self._with_mocked_get_request();
        self._when_sending_value('cool_value');
        self._then_request_payload_matches('cool_value');

    def test_http_messaging_service__calls_configured_endpoint_resource(self):
        self._given_settings();
        self._with_api_resource('/my-resource');
        self._given_http_connection();
        self._given_messaging_service();
        self._with_mocked_get_request();
        self._when_sending_value('unprocessed_value');
        self._then_request_resource_matches('/my-resource');

    def test_http_messaging_service__payload_sent_as_text(self):
        self._given_settings();
        self._with_api_resource('/unprocessed');
        self._given_http_connection();
        self._given_messaging_service();
        self._with_mocked_get_request();
        self._when_sending_value('unprocessed_value');
        self._then_payload_sent_as_text();

    def _given_messaging_service(self):
        self._messagingService = HttpMessagingService(
            self._http_connection, self._settings
        );
    
    def _given_settings(self):
        self._settings = Mock(spec=IMessengerApiSettings);
        self._settings.messenger_api_method_send_message = '';

    def _with_api_endpoint(self, base_url: str):
        self._settings.messenger_api_base_url = base_url;
    
    def _with_api_resource(self, resource: str):
        self._settings.messenger_api_method_send_message = resource;
    
    def _given_http_connection(self):
        self._http_connection = Mock(spec=HTTPConnection);
    
    def _with_mocked_get_request(self):
        self._mocked_get_request = MagicMock(spec=self._http_connection.request);
        self._http_connection.request = self._mocked_get_request;
    
    def _when_sending_value(self, payload: str):
        self._messagingService.sendStatus(payload);
    
    def _then_request_issued(self):
        self._mocked_get_request.assert_called_once_with('POST', ANY, body=ANY, headers=ANY);

    def _then_request_payload_matches(self, payload: str):
        raw_payload = bytes(payload, 'utf-8');
        self._mocked_get_request.assert_called_once_with(ANY, ANY, body=raw_payload, headers=ANY);
    
    def _then_request_resource_matches(self, resource: str):
        self._mocked_get_request.assert_called_once_with(ANY, resource, body=ANY, headers=ANY);
    
    def _then_payload_sent_as_text(self):
        self._mocked_get_request.assert_called_once_with(ANY, ANY, body=ANY, headers={
            "Content-Type": "text/plain"
        });