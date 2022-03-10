from access_system.central_access_system import ICentralAccessSystem
from settings.api_settings import IPresenceApiSettings
from settings.settings import ISettings
from exceptions.connection_timeout_error import ConnectionTimeoutException
from datetime import date
from time import sleep
from logging import Logger


class CentralAccessSystemRetryDecorator(ICentralAccessSystem):
    def __init__(self, settings: IPresenceApiSettings, accessSystem: ICentralAccessSystem):
        self.settings = settings;
        self.accessSystem = accessSystem;
        self.logger = Logger(f"{CentralAccessSystemRetryDecorator.__name__}Logger");
    
    def getEmployeeCount(self, date: date) -> int:
        maxRetries = self.settings.presence_api_max_retry_count;

        for retry in range(maxRetries):
            try:
                return self.accessSystem.getEmployeeCount(date);

            except ConnectionTimeoutException as ex:
                self.logger.error(
                    "Caught connection time out error '%s'", 
                    ConnectionTimeoutException.__name__);
                
                isRetryLimitReached = retry == maxRetries-1
                if not isRetryLimitReached:
                    self.logger.warning(
                        "Retry limit %i/%i not yet reached. Ignoring and retrying...", 
                        retry, maxRetries);
                else:
                    self.logger.critical("Retry limit %i/%i reached!", retry, maxRetries);
                    raise;
                
                retryInterval = self.settings.accessSystemErrorRetryIntervalSeconds;
                
                self.logger.info("Waiting %d seconds before next retry", retryInterval);
                sleep(retryInterval);
