from datetime import date


class PresenceCycleCommand:
    _employee_count: int
    _counting_date: date

    def __init__(self, counting_date: date, employee_count: int):
        self._employee_count = employee_count
        self._counting_date = counting_date
    
    @property
    def employee_count(self) -> int:
        return self._employee_count

    @property
    def counting_date(self) -> date:
        return self._counting_date
