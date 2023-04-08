import unittest
from datetime import date
from http import HTTPStatus
from unittest.mock import Mock, patch

from requests import Response

from access_system.api_central_access_system import ApiCentralAccessSystem
from access_system.central_access_system import ICentralAccessSystem
from settings.api_settings import IPresenceApiSettings
from settings.settings import import_settings


class ApiCentralAccessSystemTest(unittest.TestCase):
    _access_system: ICentralAccessSystem = None
    _http_response: Response = None
    _presence_count: int
    _settings: IPresenceApiSettings

    @patch("access_system.api_central_access_system.requests.get")
    def test_getPresenceCount_parsesAndSucceeds(self, requests_get_mock: object):
        self._given_settings()
        self._given_central_access_system()
        self._with_http_response(requests_get_mock, "123", HTTPStatus.OK)
        self._when_accessing_presence_data()
        self._then_count_equals(123)

    @patch("access_system.api_central_access_system.requests.get")
    def test_getPresenceCount_returnsNegativeCountIfStatusCodeNot200(self, requests_get_mock: object):
        self._given_settings()
        self._given_central_access_system()
        self._with_http_response(
            requests_get_mock,
            HTTPStatus(HTTPStatus.REQUEST_TIMEOUT).phrase,
            HTTPStatus.REQUEST_TIMEOUT)
        self._when_accessing_presence_data()
        self._then_is_negative(self._presence_count)

    # TODO: move this into a dedicated integration test file
    @unittest.skip('Calls PROD APIs')
    def test_PRODUCTIION_getPresenceCount_parsesAndSucceeds(self):
        self._given_settings()
        self._given_central_access_system()
        self._when_accessing_presence_data()
        self._then_is_positive(self._presence_count)

    def _given_central_access_system(self):
        self._access_system = ApiCentralAccessSystem(self._settings)

    def _given_settings(self):
        self._settings = import_settings('config/settings.integration.json')

    def _with_http_response(
            self,
            requests_get_mock: object,
            response_body: str,
            http_status_code: int
    ):
        self._http_response: Response = Mock(spec=Response)
        self._http_response.status_code = http_status_code.value
        self._http_response.text = response_body
        requests_get_mock.return_value = self._http_response

    def _when_accessing_presence_data(self):
        self._presence_count = self._access_system.getEmployeeCount(
            date(2021, 1, 1)
        )

    def _with_throwing_http_request(self, ):
        def raising_request(method, url):
            raise NotImplementedError()

        self._http_connection.request = raising_request

    def _then_count_equals(self, count: int):
        self.assertEqual(self._presence_count, count)

    def _then_is_negative(self, count: int):
        self.assertLess(count, 0)

    def _then_is_positive(self, count: int):
        self.assertGreaterEqual(count, 0)
