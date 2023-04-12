from unittest import TestCase

from container.containers import Container


class TestContainer(TestCase):
    _container: Container

    def setUp(self) -> None:
        self._container = Container()

    def test_PresenceBotService_succeeds(self):
        self._container.PresenceBotService()