import unittest
from unittest.mock import MagicMock, Mock, create_autospec, patch
from access_system.central_access_system import ICentralAccessSystem
from access_system.central_access_system_retry_decorator import CentralAccessSystemRetryDecorator
from exceptions.connection_timeout_error import ConnectionTimeoutException
from datetime import date

from settings.api_settings import IApiSettings

class CentralAccessSystemRetryDecoratorTest(unittest.TestCase):
    accessSystem: ICentralAccessSystem = None;
    decoratedAccessSystem: ICentralAccessSystem = None;

    def test_cleanup(self):
        print("Cleaning up");
        patch.stopall();

    def setUp(self):
        self.addCleanup(self.test_cleanup);

    def given_settings(self):
        self.settings = Mock(spec=IApiSettings);
        self.settings.presence_api_base_url = "http://localhost";
        self.settings.presence_api_endpoint_get_employee_count = "/presence";
        self.settings.accessSystemErrorRetryIntervalSeconds = 0;
        self.settings.presence_api_max_retry_count = 1

    def test_getEmployeeCount_WhenSuccessfulCalledOnlyOnce(self):
        self._given_configuredAccessSystem();
        self._with_getEmployeeCountReturnValue(123);
        self._when_fetchingEmployeeCount();
        self.then_getEmployeeCountWasCalled(times=1);

    def test_getEmployeeCount_withLoginTimeout_RetriesTriggered(self):
        self._given_configuredAccessSystem();
        self.with_maxRetryCount(3);
        self.with_failingRequest();
        
        self.assertRaises(ConnectionTimeoutException, self._when_fetchingEmployeeCount);
        self._then_getEmployeeCountWasRetried();

    def _given_configuredAccessSystem(self):
        self.given_settings();
        self.given_AccessSystem();
        
    def given_AccessSystem(self):
        self.accessSystem = Mock(spec=ICentralAccessSystem);
        self.decoratedAccessSystem = CentralAccessSystemRetryDecorator(
            self.settings, 
            self.accessSystem
        );

    def _with_getEmployeeCountReturnValue(self, return_value: any):
        patch.object(
            self.accessSystem, 
            ICentralAccessSystem.getEmployeeCount.__name__,
            return_value=return_value
        ).start();

    def with_maxRetryCount(self, retryCount: int):
        self.settings.presence_api_max_retry_count = retryCount;

    def with_failingRequest(self):        
        get_employee_count_mock = MagicMock(return_value=3);
        get_employee_count_mock.side_effect = ConnectionTimeoutException("Fake timeout reached.");
        
        self.accessSystem.getEmployeeCount = get_employee_count_mock;

    def _when_fetchingEmployeeCount(self):
        today = date(2021, 1, 1);
        self.decoratedAccessSystem.getEmployeeCount(today);

    def _then_getEmployeeCountWasRetried(self): 
        self.then_getEmployeeCountWasCalled(times=self.settings.presence_api_max_retry_count);
    
    def then_getEmployeeCountWasCalled(self, times: int): self.then_mockCalled(self.accessSystem.getEmployeeCount, times);
    def then_mockCalled(self, mock: Mock, times: int):
        actualCallCount = mock.call_count;
        self.assertEqual(
            actualCallCount, 
            times, 
            f"Expected mock to be called {times} times but actually was called {actualCallCount} times."
        );
        