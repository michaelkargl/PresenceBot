from datetime import date
from email import message
from access_system.central_access_system import ICentralAccessSystem
from messaging.messaging_service import IMessagingService
from messaging.message_builder import IMessageBuilder
from logging import Logger

class IPresenceBotService:
    def trigger_presence_bot(self, date: date):
        """Triggers one presence bot detection cycle"""

class PresenceBotService(IPresenceBotService):
    def __init__(self,  logger: Logger,
                        messaging_service: IMessagingService[str], 
                        access_system: ICentralAccessSystem, 
                        message_builder: IMessageBuilder[int, str]):
        self._logger = logger;
        self._messaging_service = messaging_service;
        self._access_system = access_system;
        self._message_builder = message_builder;
        self._date = date.min;
        self._last_employee_count = 0;

    def _has_employee_count_changed(self, count: int):
        return self._last_employee_count != count;

    def _is_valid_employee_count(self, count: int):
        return count >= 0;

    def _is_new_day(self, date: date):
        return self._date != date;
    
    def _reset_state(self):
        # starting afresh without comparing to yesterday
        self._last_employee_count = -1;

    def trigger_presence_bot(self, date: date):
        if self._is_new_day(date):
            self._logger.info("A new day has started!");
            self._date = date;
            self._reset_state();

        self._logger.debug("Fetching employee count...");
        employeeCount =  self._access_system.getEmployeeCount(date);
        self._logger.debug("Current employee count %i", employeeCount);
        
        if not self._is_valid_employee_count(employeeCount):
            self._logger.error("Retrieved employee count is invalid. Skipping cycle...");
            return;
        if not self._has_employee_count_changed(employeeCount):
            self._logger.info("Employee count has not changed since last time. Skipping cycle...");
            return;
        
        self._logger.debug("Preparing message...");
        message = self._message_builder.build(employeeCount);
        
        self._logger.info("Sending status message: %s", message);
        self._messaging_service.sendStatus(message);        
        
        self._last_employee_count = employeeCount;
