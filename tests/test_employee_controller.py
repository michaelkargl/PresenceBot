import unittest
from typing import Any
from flask import Flask
from http import HTTPStatus
from unittest.mock import Mock, patch
from flask.testing import FlaskClient
from werkzeug.test import TestResponse
from settings.settings import ISettings
from exceptions.connection_timeout_error import ConnectionTimeoutException
from access_system.central_access_system import ICentralAccessSystem

with patch('settings.settings.import_settings', lambda file: Mock(spec=ISettings)):
    import employees_controller as controller

# Note: Flask logs error messages to console, so tests might seem failing
class TestEmployeeController(unittest.TestCase):
    _access_system: ICentralAccessSystem = None;
    _flaskClient: FlaskClient = None;
    _response: TestResponse = None;

    def test_settings_mocked_on_import(self):
        self.assertIsInstance(controller._settings, Mock);
        self.assertIsInstance(controller._settings, ISettings);

    def test_access_system_mocked_on_test_setup(self):
        self._given_access_system();
        self._given_employee_controller();
        self.assertIsInstance(controller._access_system, Mock);

    def test_presence_returns_employee_count_json_on_success(self):
        self._given_access_system();
        self._with_get_employee_count_function(lambda _: 4);
        self._given_employee_controller();
        self._when_invoking_presence_endpoint();
        self._then_http_response_status(HTTPStatus.OK);
        self._then_http_response_data_equals(b'4');

    def test_presence_returns_500_if_unknown_exceptions_thrown(self):
        def raising_function(_):  raise NotImplementedError();
        self._given_access_system();
        self._with_get_employee_count_function(raising_function);
        self._given_employee_controller(request_handler_error_catching=True);
        self._when_invoking_presence_endpoint();
        self._then_http_response_status(HTTPStatus.INTERNAL_SERVER_ERROR);
    
    def test_presence_returns_408_on_get_employee_count_timeout(self):
        def raising_function(_): raise ConnectionTimeoutException();
        self._given_access_system();
        self._with_get_employee_count_function(raising_function);
        self._given_employee_controller(request_handler_error_catching=True);
        self._when_invoking_presence_endpoint();
        self._then_http_response_status(HTTPStatus.REQUEST_TIMEOUT);
    
    def test_presence_does_not_respond_with_employeecount_json_dump_on_error(self):
        def raising_function(_):  raise NotImplementedError();
        self._given_access_system();
        self._with_get_employee_count_function(raising_function);
        self._given_employee_controller(request_handler_error_catching=True);

        with patch('json.dumps') as json_mock:
            self._when_invoking_presence_endpoint();
            json_mock.assert_not_called();

    def _given_employee_controller(self, request_handler_error_catching = False):
        app: Flask = controller.app;
        app.testing = not request_handler_error_catching;

        self._flaskClient = app.test_client();
        controller._access_system = self._access_system;
        
    def _given_access_system(self):
        self._access_system = Mock(spec=ICentralAccessSystem);

    def _with_get_employee_count_function(self, get_employee_count_lambda: lambda date: int):
        self._access_system.getEmployeeCount = get_employee_count_lambda;

    def _when_invoking_presence_endpoint(self):
        self._response = self._flaskClient.get('/presence');

    def _then_http_response_status(self, status: HTTPStatus):
        self.assertEqual(self._response.status_code, status.value);

    def _then_http_response_data_equals(self, data: Any):
        self.assertEqual(self._response.data, data);