from typing import Generic, TypeVar

TTestCase = TypeVar("TTestCase")


class BddStyleTest(Generic[TTestCase]):

    def and_(self) -> TTestCase:
        return self

    def or_(self) -> TTestCase:
        return self

    def but_(self) -> TTestCase:
        return self
