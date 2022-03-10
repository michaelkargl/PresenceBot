import unittest
import json;
from unittest.mock import Mock;
from messaging.forms_messaging_service import FormsMessagingService
from messaging.message_builder import IMessageBuilder
from settings.settings import import_settings

class FormsMessagingServiceIntegrationTest(unittest.TestCase):
    
    @unittest.skip('Acutally makes calls to the live environments.')
    def test_sendMessageToTestEnvironment_doesNotThrow(self):
        self._given_settings('config/integration_test_settings.json');
        self._given_MessageBuilder(message_result=json.dumps([{
            "n": "employeecount",
            "v": 12,
            "t": 0,
            "bn": "presence-bot",
            "bu": "humans",
            "bt": -1
        }]));
        self._given_messagingService();
        self._when_sendingStatus();

    def _given_settings(self, config_file_path: str):
        self.settings = import_settings(config_file_path);
    
    def _given_messagingService(self):
        self.messagingService = FormsMessagingService(self.settings, self.messageBuilder);

    def _given_MessageBuilder(self, message_result: str):
        def mockedBuild(self): return message_result;
        self.messageBuilder = Mock(spec=IMessageBuilder[int, str]);
        self.messageBuilder.build = mockedBuild;

    def _when_sendingStatus(self):
        unused_count = -1;
        self.messagingService.send(unused_count);