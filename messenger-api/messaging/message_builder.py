from typing import Generic, TypeVar
from abc import abstractmethod

TMessage = TypeVar("TMessage");

class IMessageBuilder(Generic[TMessage]):
    @abstractmethod
    def build(self) -> TMessage:
        raise NotImplementedError();
