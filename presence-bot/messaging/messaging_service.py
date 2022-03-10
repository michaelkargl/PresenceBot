from typing import TypeVar, Generic

TValue = TypeVar("TValue");

class IMessagingService(Generic[TValue]):
    def sendStatus(self, value: TValue):
        """sends a value to a receiver"""
        pass
