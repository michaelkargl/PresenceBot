import datetime
import unittest
from presence_bot_service import IPresenceBotService, PresenceBotService
from unittest.mock import MagicMock, Mock, create_autospec
from access_system.central_access_system import ICentralAccessSystem
from messaging.messaging_service import IMessagingService
from messaging.message_builder import IMessageBuilder
from logging import Logger;

class PresenceBotServiceTest(unittest.TestCase):
    _message_builder: IMessageBuilder
    _messaging_service: IMessagingService[str] = None;
    _access_system: ICentralAccessSystem  = None;
    _presence_bot_service: IPresenceBotService  = None;
    _logger: Logger = None;

    def tearDown(self):
        if (self._messaging_service != None):
            self._messaging_service.reset_mock();
        if (self._access_system != None):
            self._access_system.reset_mock();

    def test_trigger_presence_bot_success(self):
        self.given_presence_bot_service();
        self.with_access_system_employee_count_return_value(4);
        
        self.when_triggering_precence_bot(datetime.date.min);

        self.then_access_system_was_called();
        self.then_messaging_service_called(input_value='4');

    def test_trigger_messaging_only_distinct_employee_counts(self):
        self.given_presence_bot_service();
        self.with_access_system_employee_count_return_value(4);

        date = datetime.date(2021, 1, 1);
        self.when_triggering_precence_bot(date);
        self.when_triggering_precence_bot(date);
        self.when_triggering_precence_bot(date);

        self.then_messaging_service_called(times = 1, input_value='4');

    def test_trigger_triggers_on_new_day_with_positive_count(self):
        today = datetime.date(2021, 1, 1);
        tomorrow = today + datetime.timedelta(days=1);

        self.given_presence_bot_service();
        
        self.with_access_system_employee_count_return_value(1);
        self.when_triggering_precence_bot(today);

        self.helper_reset_messaging_service_send_status_call_count();
        self.with_access_system_employee_count_return_value(2);
        self.when_triggering_precence_bot(tomorrow);
        self.then_messaging_service_called(times = 1, input_value = '2');

    def test_trigger_single_call_on_next_day_with_zero_employees(self):
        today = datetime.date(2021, 1, 1);
        tomorrow = today + datetime.timedelta(days=1);

        self.given_presence_bot_service();

        self.with_access_system_employee_count_return_value(8);
        self.when_triggering_precence_bot(today);
        self.helper_reset_messaging_service_send_status_call_count();

        # new daybreak, no employees entered yet
        self.with_access_system_employee_count_return_value(0);
        self.when_triggering_precence_bot(tomorrow);

        self.then_messaging_service_called(times = 1, input_value = '0');

    def test_trigger_resetsStateOnNewDay(self):
        today = datetime.date(2021, 1, 1);
        tomorrow = today + datetime.timedelta(days=1);        

        self.given_presence_bot_service();

        self.with_access_system_employee_count_return_value(8);
        self.when_triggering_precence_bot(today);
        self.helper_reset_messaging_service_send_status_call_count();

        self.with_access_system_employee_count_return_value(2);
        self.when_triggering_precence_bot(tomorrow);

        self.then_messaging_service_called(times = 1, input_value = '2');


    def helper_reset_messaging_service_send_status_call_count(self):
        self._messaging_service.sendStatus.reset_mock();
    
    def given_message_builder(self):
        self._message_builder = Mock(spec=IMessageBuilder[int, str]);
        self.with_tostring_message_build_function();

    def given_logger(self):
        self._logger = Mock(spec=Logger);

    def given_messaging_service(self):
        self._messaging_service = create_autospec(IMessagingService[str]);
        self._messaging_service.sendStatus = MagicMock();

    def given_mocked_access_system(self):
        self._access_system = Mock(spec=ICentralAccessSystem);

    def with_access_system_employee_count_return_value(self, employeeCount: int):
        self._access_system.getEmployeeCount = MagicMock(return_value = employeeCount);

    def with_tostring_message_build_function(self):
        self._message_builder.build = str;


    def given_presence_bot_service(self):
        self.given_message_builder();
        self.given_messaging_service();
        self.given_mocked_access_system();
        self.given_logger();

        self._presence_bot_service = PresenceBotService(
            self._logger,
            self._messaging_service,
            self._access_system,
            self._message_builder
        );

    def when_triggering_precence_bot(self, date):
        self._presence_bot_service.trigger_presence_bot(date);

    def then_access_system_was_called(self, times = 1):
        self._access_system.getEmployeeCount.assert_called();
        self.assertEqual(
            self._access_system.getEmployeeCount.call_count,
            times,
            "Expected mock call count differs from reality."
        );

    def then_messaging_service_called(self, times: int = 1, input_value: str = '4'):
        messenger = self._messaging_service;
        
        if (times == 0):
            messenger.sendStatus.assert_not_called();
        else:
            messenger.sendStatus.assert_called_with(input_value);
    
        self.assertEqual(
            messenger.sendStatus.call_count, 
            times, 
            "Expected mock call count differs from reality."
        );

if __name__ == '__main__':
    unittest.main()