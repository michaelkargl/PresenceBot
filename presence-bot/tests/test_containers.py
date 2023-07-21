from unittest import TestCase

from container.containers import Container


class TestContainer(TestCase):
    _container: Container

    def setUp(self) -> None:
        self._container = Container()

    def test_PresenceBotService_succeeds(self):
        self._container.PresenceBotService()

    def test_LoggingMessagingService_succeeds(self):
        self._container._LoggingMessagingService()

    def test_HttpMessagingService_succeeds(self):
        self._container._HttpMessagingService()