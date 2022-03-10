import unittest
from datetime import date
from access_system.dom_genius_service import ICentralAccessSystem
from access_system.dom_genius_service import DomGeniusService
from config import config_from_json
from settings.settings import ISettings, Settings

class CentralAccessSystemIntegrationTest(unittest.TestCase):
    _access_system: ICentralAccessSystem = None;
    _settings: ISettings = None;
    _presence_count: int;

    @unittest.skip('Calls PROD APIs. Configure service using .secrets config')
    def test_PRODUCTIION_getPresenceCount_parsesAndSucceeds(self):
        self._given_settings('.secrets/integration_test_settings.json');
        self._given_central_access_system();
        self._when_accessing_presence_data(date(2021, 10, 25));
        self._then_count_equals(5);

    def _given_settings(self, settings_file: str):
        self._settings = Settings(
            config_from_json(settings_file, read_from_file=True)
        );

    def _given_central_access_system(self):
        self._access_system = DomGeniusService(self._settings);

    def _when_accessing_presence_data(self, date: date):
        self._presence_count = self._access_system.getEmployeeCount(date);

    def _then_count_equals(self, count: int):
        self.assertEqual(self._presence_count, count);

    def _then_count_greater(self, n: int):
        self.assertGreater(
            self._presence_count,
            n, 
            "Expected count to be greater {0} but was {1}".format(n, self._presence_count)
        );