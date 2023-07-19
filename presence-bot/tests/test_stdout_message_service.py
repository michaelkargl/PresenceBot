from unittest import TestCase

from container.containers import Container


class TestStdoutMessageService(TestCase):
    def test(self):
        message_service = Container.MessagingService
