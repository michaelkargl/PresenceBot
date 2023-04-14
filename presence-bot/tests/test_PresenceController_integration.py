import datetime
from typing import Optional
from unittest import TestCase
from http import HTTPStatus
from unittest.mock import Mock

import orjson
import parameterized as parameterized
from flask import Response, Flask

from application import app
from container.containers import Container
from messaging.messaging_service import IMessagingService
from messaging.dtos.presence_message_v1 import PresenceMessageV1
from settings.settings import ISettings


class TestPresenceController(TestCase):
    _app: Flask
    _container: Container

    def setUp(self) -> None:
        self._app = app.test_client()
        self._app.container = Container()

    def test_presence_index__given_no_api_key__forbidden(self):
        response = self._post_presence()
        self._assert_forbidden(response)

    # this seems to work only if executing the entire test suite / class
    @parameterized.parameterized.expand([
        ("",),
        ("ABC",),
    ])
    def test_presence_index__given_wrong_api_key__forbidden(self, api_key: str):
        response = self._post_presence(api_key)
        self._assert_forbidden(response)

    def test_presence_index__given_correct_api_key__no_content(self):
        with self._app.container.Settings.override(self._build_settings("ApiSecret!")):
            with self._app.container.HttpMessagingService.override(Mock(spec=IMessagingService)):
                response = self._post_presence("ApiSecret!")
                self._assert_no_content(response)

    def _post_presence(self, api_key: Optional[str] = None):
        headers = {} if not api_key else {
            'X-API-Key': api_key
        }
        message = PresenceMessageV1(datetime.date.today(), 111)
        message_payload = orjson.dumps(message.__dict__)
        print(message_payload)
        return self._app.post('/presence/', headers=headers, data=message_payload)

    def _assert_forbidden(self, response: Response):
        self._assert_http_status(response, HTTPStatus.FORBIDDEN)

    def _assert_no_content(self, response: Response):
        self._assert_http_status(response, HTTPStatus.NO_CONTENT)

    def _assert_http_status(self, response: Response, status_code: int):
        self.assertEqual(status_code, response.status_code)

    @staticmethod
    def _build_settings(api_key: str) -> ISettings:
        settings: ISettings = Mock(spec=ISettings)
        settings.clientSecret = api_key
        return settings
