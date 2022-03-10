import json
import unittest
from messaging.message_builder import IMessageBuilder
from messaging.employee_count_message_builder import EmployeeCountMessageBuilder;
from typing import List, Dict
from kpn_senml import SenmlPack

class EmployeeCountMessageBuilderTest(unittest.TestCase):
    messageBuilder: IMessageBuilder = None;
    employeeCount: int = -1;
    message: str;

    def test_buildMessage_MessageNotEmpty(self):
        self._given_messageBuilder();
        self._given_employeeCount(123);
        self._when_buildingMessage();
        self._then_messageNotEmpty();

    def test_buildMessage_JsonMessageReturned(self):
        self._given_messageBuilder();
        self._given_employeeCount(456);
        self._when_buildingMessage();
        self._then_messageIsValidJson();

    def test_buildMessage_SenmlPacketReturned(self):
        self._given_messageBuilder();
        self._given_employeeCount(789);
        self._when_buildingMessage();
        self._then_messageRepresentsSenmlPacket();


    def _given_messageBuilder(self):
        self.messageBuilder = EmployeeCountMessageBuilder();

    def _given_employeeCount(self, count: int):
        self.employeeCount = count;

    def _when_buildingMessage(self):
        self.message = self.messageBuilder.build(self.employeeCount);
        print(f"Built message {self.message}");

    def _then_messageNotEmpty(self):
        self.assertIsNotNone(self.message);
        self.assertNotEqual(self.message, "");

    def _then_messageIsValidJson(self):
        self._then_messageNotEmpty()
        self.assertIsInstance(self.message, str);
        
        try:
            jsonMessage = json.loads(self.message);
        except:
            self.fail(f"Unable to parse the message as JSON. message={self.message}");


    def _then_messageRepresentsSenmlPacket(self):
        pack = SenmlPack("presence-bot");

        try:
            pack.from_json(self.message);
        except KeyError:
            self.fail(f"The message is not a valid senml pack. Message={self.message}");