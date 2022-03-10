from messaging.messaging_service import IMessagingService

class StdoutMessageService(IMessagingService[str]):
    def sendStatus(self, value: str):
        print(value);