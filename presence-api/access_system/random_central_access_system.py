from datetime import date
from access_system.central_access_system import ICentralAccessSystem
from random import randint

class RandomCentralAccessSystem(ICentralAccessSystem):
    def __init__(self, min_range: int, max_range: int):
        self._min_range = min_range;
        self._max_range = max_range;

    def getEmployeeCount(self, date: date) -> int:
        return randint(self._min_range, self._max_range);