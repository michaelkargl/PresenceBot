from unittest.mock import Mock
from messaging.aggregate_messaging_service import AggregateMessagingService;

import unittest


class TestAggregateMessagingService(unittest.TestCase):

    def test_sendStatus_succeedsWithEmptyList(self):
        service = AggregateMessagingService[str]([]);
        service.sendStatus("");
    
    def test_sendStatus_callsAllProvidedServices(self):
        message = "test_message"
        services = [
            self._createMockedMessagingService(),
            self._createMockedMessagingService(),
            self._createMockedMessagingService()
        ];
        
        service = AggregateMessagingService[str](services);
        service.sendStatus(message);
        
        for service in services:
            service.sendStatus.assert_called_once_with(message);

    def _createMockedMessagingService(self) -> Mock:
        return Mock(sendStatus=Mock());