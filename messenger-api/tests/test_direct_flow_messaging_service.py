from typing import Dict
import unittest
from unittest.mock import ANY, Mock, patch
from settings.direct_message_settings import IDirectMessageSettings
from messaging.direct_flow_messaging_service import DirectFlowMessagingService

class TestDirectFlowMessagingService(unittest.TestCase):
    _settings: IDirectMessageSettings;
    _message_service: DirectFlowMessagingService;

    @patch('requests.post')
    def test__send__message_is_sent_as_is(self, post_request_mock):
        expected_message = "cool message";
        self._given_settings();
        self._with_setting_messageReceiver("not_used");
        self._given_messaging_service();
        self._when_sending_message(expected_message);

        self._then_request_called_with(post_request_mock, expected_message);

    @patch('requests.post')
    def test__send__message_has_expected_headers(self, post_request_mock):
        self._given_settings();
        self._with_setting_messageReceiver("unchecked_receiver");
        self._given_messaging_service();
        self._when_sending_message("unchecked_payload");

        self._then_request_contains_headers(post_request_mock, {
            "Content-Type": "application/json"
        });

    @patch('requests.post')
    def test__send__message_sent_to_configured_receiver(self, post_request_mock):
        expected_receiver = "http://expected_receiver_url.at";
        self._given_settings();
        self._with_setting_messageReceiver(expected_receiver);
        self._given_messaging_service();
        self._when_sending_message("yolo");

        self._then_request_send_to(post_request_mock, expected_receiver);

    def _given_messaging_service(self):
        self._message_service = DirectFlowMessagingService(self._settings);

    def _given_settings(self):
        self._settings = Mock(spec=IDirectMessageSettings);
        
    def _with_setting_messageReceiver(self, url: str):
        self._settings.messageReceiver = url

    def _when_sending_message(self, message: str):
        self._message_service.send(message);

    def _then_request_called_with(self, mock: Mock, payload: str):
        mock.assert_called_once_with(ANY, data=payload, headers=ANY);

    def _then_request_contains_headers(self, mock: Mock, headers: Dict[str, str]):
        mock.assert_called_once_with(ANY, data=ANY, headers=headers);

    def _then_request_send_to(self, mock: Mock, url: str):
        mock.assert_called_once_with(url, data=ANY, headers=ANY);
