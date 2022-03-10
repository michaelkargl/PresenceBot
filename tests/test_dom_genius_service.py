import unittest
from settings.settings import ISettings
from tests.dom_genius_service_test_base import DomGeniusServiceTestBase
from access_system.dom_genius_service import DomGeniusService
from requests.sessions import Session
from typing import List, Dict, Union
from unittest.mock import Mock
from datetime import date
from exceptions.connection_timeout_error import ConnectionTimeoutException

class DomGeniusServiceTest(DomGeniusServiceTestBase):
    settings: ISettings = None;
    accessSystem: DomGeniusService = None;
    httpSession: Session = None;
    
    accessList: List[Dict[str, Union[date, str]]] = [];
    employeeCount: int;
    
    def test_getLiveAccessList_throwsExceptionOnTimeout(self):
        self.given_settings();
        self.given_AccessSystem();
        self.with_timeoutedSession();        
        self.assertRaises(ConnectionTimeoutException, self.when_gettingAccessList);

    def test_getEmployeeCount_calledExpectedAmountOfTimes(self):
        self.given_settings();
        self.given_AccessSystem();
        self.with_successfulLogin();
        self.when_fetchingEmployeeCount();
        self.then_getEmployeeCountWasCalled(times=1);

    def when_gettingAccessList(self):
        self.accessList = self.accessSystem.getLiveAccessList();

    def when_fetchingEmployeeCount(self):
        today = date(2021, 1, 1);
        self.accessSystem.getEmployeeCount(today);

    def then_AccessListHasSize(self, size: int): self.assertEqual(len(self.accessList), size);
    def then_AccessListIsEmpty(self): self.then_AccessListHasSize(0);


if __name__ == '__main__':
    unittest.main();