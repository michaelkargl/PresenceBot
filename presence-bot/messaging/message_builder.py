from typing import Generic, TypeVar
from abc import abstractmethod

TValue = TypeVar("TValue");
TMessage = TypeVar("TMessage");

class IMessageBuilder(Generic[TValue, TMessage]):
    @abstractmethod
    def build(self, value: TValue) -> TMessage:
        raise NotImplementedError();
