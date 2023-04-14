import datetime


class PresenceMessageV1:
    date: datetime.date
    count: int

    def __init__(self, date: datetime.date, count: int):
        self.date = date
        self.count = count