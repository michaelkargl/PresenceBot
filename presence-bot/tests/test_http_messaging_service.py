import logging
from logging import Logger
import unittest

from logger.logger_builder import LoggerBuilder
from logger.stdout_logger_factory import StdoutLoggerFactory
from http.client import HTTPConnection
from typing import Callable
from unittest.mock import ANY, MagicMock, Mock, patch
from requests import Response

from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from messaging.http_messaging_service import HttpMessagingService
from settings.api_settings import IMessengerApiSettings


class TestHttpMessagingService(unittest.TestCase):
    _messagingService: HttpMessagingService
    _settings: IMessengerApiSettings
    _http_connection: HTTPConnection
    # represents a requests.post method
    _mocked_post_request: Callable[..., Response]

    @patch('messaging.http_messaging_service.requests.post')
    def test_http_messaging_service__issues_post_request(self, requests_post_mock: object):
        self._given_settings()
        self._given_messaging_service()
        self._with_mocked_post_request(requests_post_mock)
        self._when_sending_value('unprocessed_value')
        self._then_request_issued('unprocessed_value', "text/plain")

    def _given_messaging_service(self):
        logger = TestHttpMessagingService._create_test_logger()
        self._messagingService = HttpMessagingService(self._settings, logger)

    def _given_settings(self):
        self._settings = Mock(spec=IMessengerApiSettings)
        self._settings.messenger_api_method_send_message = 'http:dummyurl'

    def _with_api_endpoint(self, base_url: str):
        self._settings.messenger_api_base_url = base_url

    def _with_api_resource(self, resource: str):
        self._settings.messenger_api_method_send_message = resource

    def _with_mocked_post_request(self, requests_post_mock: object):
        response = MagicMock(spec=Response)
        requests_post_mock.return_value = response
        self._mocked_post_request = requests_post_mock;

    def _when_sending_value(self, payload: str):
        self._messagingService.sendStatus(payload)

    def _then_request_issued(self, payload: str, content_type: str):
        self._mocked_post_request.assert_called_once_with(url=ANY, data=payload, headers={
            'Content-Type': content_type
        })

    @staticmethod
    def _create_test_logger() -> Logger:
        builder = LoggerBuilder(StdoutLoggerConfigurator(logging.DEBUG))
        return StdoutLoggerFactory(builder).create(TestHttpMessagingService.__name__);