#!/bin/env python3
import datetime
import logging
import sys
import time
from logging import Logger
from typing import List

from access_system.api_central_access_system import ApiCentralAccessSystem
from access_system.central_access_system import ICentralAccessSystem
from access_system.central_access_system_retry_decorator import CentralAccessSystemRetryDecorator
from logger.logger_builder import LoggerBuilder
from logger.logger_director import LoggerDirector
from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from messaging.aggregate_messaging_service import AggregateMessagingService
from messaging.employee_count_message_builder import EmployeeCountMessageBuilder
from messaging.http_messaging_service import HttpMessagingService
from messaging.messaging_service import IMessagingService
from presence_bot_service import IPresenceBotService, PresenceBotService
from settings.api_settings import IMessengerApiSettings, IPresenceApiSettings
from settings.settings import ISettings, import_settings


def _createAccessSystem(settings: IPresenceApiSettings) -> ICentralAccessSystem:
    print("Connecting to API {0}".format(settings.presence_api_endpoint_get_employee_count))
    api_access_system = ApiCentralAccessSystem(settings)

    return CentralAccessSystemRetryDecorator(settings, api_access_system)


def _createHttpMessagingService(settings: IMessengerApiSettings) -> HttpMessagingService:
    return HttpMessagingService(settings)


def _createMessagingService(settings: ISettings) -> IMessagingService[str]:
    return AggregateMessagingService([
        _createHttpMessagingService(settings)
    ])


def _createPresenceBot(settings: ISettings, logger: Logger) -> IPresenceBotService:
    return PresenceBotService(
        logger,
        _createMessagingService(settings),
        _createAccessSystem(settings),
        EmployeeCountMessageBuilder()
    )


def main(argv: List[str]):
    logging_director = LoggerDirector(
        LoggerBuilder(
            StdoutLoggerConfigurator(logging.DEBUG)
        )
    )

    logger = logging_director.construct_logger("access")

    logger.debug("Importing settings...")
    settings = import_settings('./.secrets/presence-bot_secrets.json')

    logger.debug("Setting presence bot...")
    presenceBot = _createPresenceBot(
        settings,
        logging_director.construct_logger(PresenceBotService.__name__)
    )

    while True:
        logger.debug('Triggering presence-bot cycle')
        presenceBot.trigger_presence_bot(datetime.date.today())

        logger.debug('Sleeping for %d seconds', settings.detectionCycleIntervalSeconds)
        time.sleep(settings.detectionCycleIntervalSeconds)


if __name__ == "__main__":
    main(sys.argv)
