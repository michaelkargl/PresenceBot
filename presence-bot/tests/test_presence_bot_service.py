import datetime
import unittest
from presence_bot_service import IPresenceBotService, PresenceBotService
from unittest.mock import MagicMock, Mock, create_autospec
from messaging.messaging_service import IMessagingService
from messaging.message_builder import IMessageBuilder
from logging import Logger


class PresenceBotServiceTest(unittest.TestCase):
    _message_builder: IMessageBuilder
    _messaging_service_mock: MagicMock
    _presence_bot_service: IPresenceBotService = None
    _logger: Logger = None

    def tearDown(self):
        if self._messaging_service_mock is not None:
            self._messaging_service_mock.reset_mock()

    def test_trigger_presence_bot_success(self):
        self.given_presence_bot_service()
        self.when_triggering_presence_bot(datetime.date.min, 4)
        self.then_messaging_service_called(input_value='4')

    def test_trigger_messaging_only_distinct_employee_counts(self):
        self.given_presence_bot_service()

        date = datetime.date(2021, 1, 1)
        self.when_triggering_presence_bot(date, 4)
        self.when_triggering_presence_bot(date, 4)
        self.when_triggering_presence_bot(date, 4)

        self.then_messaging_service_called(times=1, input_value='4')

    def test_trigger_triggers_on_new_day_with_positive_count(self):
        today = datetime.date(2021, 1, 1)
        tomorrow = today + datetime.timedelta(days=1)
        self.given_presence_bot_service()

        self.when_triggering_presence_bot(today, 1)
        self.helper_reset_messaging_service_send_status_call_count()

        self.when_triggering_presence_bot(tomorrow, 2)
        self.then_messaging_service_called(times=1, input_value='2')

    def test_trigger_single_call_on_next_day_with_zero_employees(self):
        today = datetime.date(2021, 1, 1)
        tomorrow = today + datetime.timedelta(days=1)
        self.given_presence_bot_service()

        self.when_triggering_presence_bot(today, 8)
        self.helper_reset_messaging_service_send_status_call_count()
        # new daybreak, no employees entered yet
        self.when_triggering_presence_bot(tomorrow, 0)

        self.then_messaging_service_called(times=1, input_value='0')

    def test_trigger_resetsStateOnNewDay(self):
        today = datetime.date(2021, 1, 1)
        tomorrow = today + datetime.timedelta(days=1)
        self.given_presence_bot_service()

        self.when_triggering_presence_bot(today, 8)
        self.helper_reset_messaging_service_send_status_call_count()

        self.when_triggering_presence_bot(tomorrow, 2)
        self.then_messaging_service_called(times=1, input_value='2')

    def helper_reset_messaging_service_send_status_call_count(self):
        self._messaging_service_mock.sendStatus.reset_mock()

    def given_message_builder(self):
        self._message_builder = Mock(spec=IMessageBuilder[int, str])
        self.with_tostring_message_build_function()

    def given_logger(self):
        self._logger = Mock(spec=Logger)

    def given_messaging_service(self):
        self._messaging_service_mock = create_autospec(IMessagingService[str])
        self._messaging_service_mock.sendStatus = MagicMock()

    def with_tostring_message_build_function(self):
        self._message_builder.build = str

    def given_presence_bot_service(self):
        self.given_message_builder()
        self.given_messaging_service()
        self.given_logger()

        self._presence_bot_service = PresenceBotService(
            self._logger,
            self._messaging_service_mock,
            self._message_builder
        )

    def when_triggering_presence_bot(self, date: datetime.date, count: int):
        self._presence_bot_service.trigger_presence_bot(date, count)

    def then_messaging_service_called(self, times: int = 1, input_value: str = '4'):
        messenger = self._messaging_service_mock

        if times == 0:
            messenger.sendStatus.assert_not_called()
        else:
            messenger.sendStatus.assert_called_with(input_value)

        self.assertEqual(
            messenger.sendStatus.call_count,
            times,
            "Expected mock call count differs from reality."
        )


if __name__ == '__main__':
    unittest.main()
