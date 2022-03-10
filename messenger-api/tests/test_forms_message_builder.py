import unittest
from messaging.forms_message_builder import FormsMessageBuilder
from typing import List


class FormsMessageBuilderTest(unittest.TestCase):
    messageBuilder: FormsMessageBuilder;
    messageResult: str;

    def test_messageBuilderWith1ElementReturnsExpectedMessage(self):
        self._given_messageBuilder();
        self._withMessagesAdded("questionId_123", [ "answer1" ]);
        self._whenBuildingMessage();

        expectedMessage = "{\"answers\": \"[{\\\"questionId\\\": \\\"questionId_123\\\", \\\"answer1\\\": \\\"answer1\\\"}]\"}"
        self._thenMessageIs(expectedMessage);

    def _given_messageBuilder(self):
        self.messageBuilder = FormsMessageBuilder();

    def _withMessagesAdded(self, questionId: str, messages: List[str]):
        counter = 1;
        for message in messages:
            self.messageBuilder.addAnswer(questionId, message, answerPosition1=counter);
            counter += 1;

    def _whenBuildingMessage(self):
        self.messageResult = self.messageBuilder.build();

    def _thenMessageIs(self, message: str):
        self.assertEqual(self.messageResult, message);
