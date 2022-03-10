import unittest
import http
from datetime import date
from unittest.mock import Mock
from werkzeug.wrappers import response
from access_system.central_access_system import ICentralAccessSystem
from access_system.api_central_access_system import ApiCentralAccessSystem
from http.client import HTTPConnection, HTTPResponse
from settings.settings import import_settings
from http import HTTPStatus
from settings.api_settings import IPresenceApiSettings

class ApiCentralAccessSystemTest(unittest.TestCase):
    _access_system: ICentralAccessSystem = None;
    _http_connection: HTTPConnection = None;
    _http_response: HTTPResponse = None;
    _presence_count: int;
    _settings: IPresenceApiSettings;

    def test_getPresenceCount_parsesAndSucceeds(self):
        self._given_http_connection();
        self._given_settings();
        self._given_central_access_system();
        self._with_utf8_binary_response("123", HTTPStatus.OK);
        self._when_accessing_presence_data();
        self._then_count_equals(123);

    def test_getPresenceCount_returnsNegativeCountIfStatusCodeNot200(self):
        self._given_http_connection();
        self._given_settings();
        self._given_central_access_system();
        self._with_utf8_binary_response(HTTPStatus.REQUEST_TIMEOUT.phrase, HTTPStatus.REQUEST_TIMEOUT);
        self._when_accessing_presence_data();
        self._then_is_negative(self._presence_count);

    def test_getPresenceCount_closesHttpConnectionOnSuccessfulRequest(self):
        self._given_http_connection();
        self._given_settings();
        self._given_central_access_system();
        self._with_utf8_binary_response("0", HTTPStatus.OK);
        self._when_accessing_presence_data();
        self._then_connection_close_called();

    def test_getPresenceCount_closesHttpConnectionOnException(self):
        self._given_http_connection();
        self._given_settings();
        self._given_central_access_system();
        self._with_throwing_http_request();
        self._with_utf8_binary_response("0", HTTPStatus.OK);
        try:
            self._when_accessing_presence_data();
        except:
            pass;
        finally:
            self._then_connection_close_called();

    @unittest.skip('Calls PROD APIs')
    def test_PRODUCTIION_getPresenceCount_parsesAndSucceeds(self):
        self._http_connection = http.client.HTTPConnection("localhost", 5000);
        self._given_settings();
        self._given_central_access_system();
        self._when_accessing_presence_data();
        self._then_count_equals(0);

    def _given_http_connection(self):
        self._http_connection = Mock(spec=HTTPConnection);
    
    def _given_central_access_system(self):
        self._access_system = ApiCentralAccessSystem(self._http_connection, self._settings);

    def _given_settings(self):
        self._settings = import_settings('config/integration_test_settings.json');

    def _with_http_response(self, response_body_lambda: lambda: bytes, http_status: HTTPStatus):
        self._http_response: HTTPResponse = Mock(spec=HTTPResponse);
        self._http_response.status = http_status.value;
        self._http_response.read = response_body_lambda;
        self._http_connection.getresponse = lambda: self._http_response;

    def _with_utf8_binary_response(self, body: str, http_status: HTTPStatus):
        self._with_http_response(lambda: bytes(body, 'utf-8'), http_status);

    def _when_accessing_presence_data(self):
        self._presence_count = self._access_system.getEmployeeCount(
            date(2021, 1, 1)
        );

    def _with_throwing_http_request(self):
        def raising_request(method, url):
            raise NotImplementedError();
        self._http_connection.request = raising_request;
    
    def _then_count_equals(self, count: int):
        self.assertEqual(self._presence_count, count);

    def _then_is_negative(self, count: int):
        self.assertLess(count, 0);

    def _then_connection_close_called(self):
        self._http_connection.close.assert_called_once();