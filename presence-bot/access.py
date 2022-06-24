#!/bin/env python3
import sys
import time
import logging
import datetime
from logging import Logger
from typing import List
from http.client import HTTPConnection

from access_system.central_access_system import ICentralAccessSystem
from access_system.api_central_access_system import ApiCentralAccessSystem
from access_system.central_access_system_retry_decorator import CentralAccessSystemRetryDecorator

from settings.settings import ISettings, import_settings
from settings.api_settings import IMessengerApiSettings, IPresenceApiSettings
from settings.mqtt_settings import IMqttSettings

from mqtt.mqtt_publisher import MqttPublisher
from paho.mqtt.client import Client as MqttClient

from messaging.messaging_service import IMessagingService
from messaging.aggregate_messaging_service import AggregateMessagingService
from messaging.http_messaging_service import HttpMessagingService
from messaging.mqtt_messaging_service import MqttMessagingService
from messaging.employee_count_message_builder import EmployeeCountMessageBuilder

from presence_bot_service import IPresenceBotService, PresenceBotService
from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from logger.logger_builder import LoggerBuilder
from logger.logger_director import LoggerDirector


def _createAccessSystem(settings: IPresenceApiSettings) -> ICentralAccessSystem:
    print("Connecting to API {0}".format(settings.presence_api_base_url));
    api_connection = HTTPConnection(settings.presence_api_base_url);
    api_access_system = ApiCentralAccessSystem(api_connection, settings);

    return CentralAccessSystemRetryDecorator(settings, api_access_system);

def _createHttpMessagingService(settings: IMessengerApiSettings) -> HttpMessagingService:
    connection = HTTPConnection(settings.messenger_api_base_url);
    return HttpMessagingService(connection, settings);

def _createMqttMessagingService(settings: IMqttSettings) -> MqttMessagingService:
    publisher = MqttPublisher(MqttClient("presence-bot"), settings);
    publisher.connect();
    return MqttMessagingService(publisher, settings);

def _createMessagingService(settings: ISettings) -> IMessagingService[str]:
    return AggregateMessagingService([
        _createHttpMessagingService(settings),
        _createMqttMessagingService(settings)
    ]);

def _createPresenceBot(settings: ISettings, logger: Logger) -> IPresenceBotService:   
    return PresenceBotService(
        logger,
        _createMessagingService(settings),
        _createAccessSystem(settings),
        EmployeeCountMessageBuilder()
    );


def main(argv: List[str]):
    logging_director = LoggerDirector(
        LoggerBuilder(
            StdoutLoggerConfigurator(logging.DEBUG)
        )
    );
    
    logger = logging_director.construct_logger("access");
    
    logger.debug("Importing settings...");
    settings = import_settings('/run/secrets/presence-bot_secrets');

    logger.debug("Setting presence bot...");
    presenceBot = _createPresenceBot(
        settings,
        logging_director.construct_logger(PresenceBotService.__name__)
    );
    
    while True:
        logger.debug('Triggering presence-bot cycle');
        presenceBot.trigger_presence_bot(datetime.date.today());

        logger.debug('Sleeping for %d seconds', settings.dectionCycleIntervalSeconds);
        time.sleep(settings.dectionCycleIntervalSeconds);

if __name__ == "__main__":
    main(sys.argv)
