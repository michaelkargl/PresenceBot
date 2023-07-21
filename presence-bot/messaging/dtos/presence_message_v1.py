import datetime


class PresenceMessageV1:
    time: datetime.datetime
    presence_count: int

    def __init__(self, time: datetime.date, presence_count: int):
        self.time = time
        self.presence_count = presence_count