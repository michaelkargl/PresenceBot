import unittest
from requests.sessions import Session
from requests.models import Response
from settings.settings import ISettings
from unittest.mock import Mock
from unittest.mock import MagicMock, create_autospec, patch
from access_system.central_access_system import ICentralAccessSystem
from access_system.dom_genius_service import DomGeniusService


class DomGeniusServiceTestBase(unittest.TestCase):
    accessSystem: DomGeniusService = None;

    def test_cleanup(self):
        print("Cleaning up");
        patch.stopall();

    def setUp(self):
        self.addCleanup(self.test_cleanup);

    def given_AccessSystem(self):
        self.accessSystem = DomGeniusService(self.settings);
        patch.object(self.accessSystem, 'getEmployeeCount', wraps=self.accessSystem.getEmployeeCount).start();

    def given_settings(self):
        self.settings: ISettings = create_autospec(ICentralAccessSystem);
        self.settings.domGeniusUser = 'test_user';
        self.settings.domGeniusPassword = 'test_password';
        self.settings.domGeniusAccessListUrl = 'test_access_url';
        self.settings.domGeniusLoginUrl = 'test_login_url';
        self.settings.accessSystemErrorRetryIntervalSeconds = 0.0;
        self.with_maxRetryCount(1);

    def with_maxRetryCount(self, retryCount: int):
        self.settings.accessSystemErrorMaxRetryCount = retryCount;

    def with_successfulLogin(self): self.with_mockedLogin(httpGetResponse="Successful");
    def with_timeoutedSession(self): self.with_mockedLogin(httpGetResponse="Kennwortneueingabe");
    def with_mockedLogin(self, httpGetResponse: str):
        httpSession = self.helper_buildHttpSession(
            httpGetResponse=self.helper_buildHttpResponse(httpGetResponse)
        );
        patch.object(DomGeniusService, 'login', return_value=httpSession).start();

    def then_getEmployeeCountWasCalled(self, times: int): self.then_mockCalled(self.accessSystem.getEmployeeCount, times);
    def then_mockCalled(self, mock: Mock, times: int):
        actualCallCount = mock.call_count;
        self.assertEqual(
            actualCallCount, 
            times, 
            f"Expected mock to be called {times} times but actually was called {actualCallCount} times."
        );

    def helper_buildHttpResponse(self, body: str) -> Response:
        response = Mock(spec=Response);
        response.text = body;
        return response;
    
    def helper_buildHttpSession(self, httpGetResponse: Response):
        session: Session = Mock(spec=Session);
        session.get = MagicMock(return_value = httpGetResponse);
        return session;

