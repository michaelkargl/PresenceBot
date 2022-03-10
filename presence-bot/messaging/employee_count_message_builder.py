import json
import time
import datetime
from messaging.message_builder import IMessageBuilder
from kpn_senml import SenmlPack, SenmlRecord

class EmployeeCountMessageBuilder(IMessageBuilder[int, str]):

    def _getNowTimestamp(self) -> int: return self._getTimestamp(datetime.datetime.now());
    def _getTimestamp(self, date: datetime.datetime) -> int:
        epochSeconds = time.mktime(date.timetuple());
        return int(epochSeconds);
    
    def build(self, value: int) -> str:
        with SenmlPack(name="presence-bot") as pack:        
            pack.base_unit = "humans";
            pack.base_time = self._getNowTimestamp();
            
            with SenmlRecord("employeecount", value=value) as record:    
                record.time = self._getNowTimestamp();
                pack.add(record);
                return pack.to_json();
