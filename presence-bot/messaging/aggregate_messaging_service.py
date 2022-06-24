from typing import Generic, List, TypeVar
from messaging.messaging_service import IMessagingService

TValue = TypeVar("TValue");

class AggregateMessagingService(Generic[TValue], IMessagingService[TValue]):
    _messagingServices: List[IMessagingService[TValue]];

    def __init__(self, messagingServices: List[IMessagingService[TValue]]) -> None:
        self._messagingServices = messagingServices;
        super().__init__()

    def sendStatus(self, value: TValue):
        for service in self._messagingServices:
            print("Sending status\n")
            service.sendStatus(value);
    
