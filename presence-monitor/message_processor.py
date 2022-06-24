
from kpn_senml import SenmlPack, SenmlRecord



class MessageProcessor:
    _senmlPack: SenmlPack;

    def __init__(self) -> None:
        self._senmlPack = SenmlPack('message_pack', self.ProcessSenmlRecord);
        self._senmlPack.add(SenmlRecord("presence-bot", callback=self.processEmployeeRecord));
        pass

    def process(self, message: str) -> None:
        try:
            print(f"interpreting json: {message}");
            self._senmlPack.from_json(message);
        except Exception as ex:
            print(f"Unable to process message {message}: {ex}");
            pass;

    # [{"n":"bananas", "v": 20 }]
    def ProcessSenmlRecord(self, record: SenmlRecord, **kwargs):
      print(f"Received {record.name} with value: {str(record.value)}");    

    # [{"n":"employees", "v": 20 }]
    def processEmployeeRecord(self, record, **kwargs):
        print(f"Received EMPLOYEES: {record.name} with value: {str(record.value)}");
