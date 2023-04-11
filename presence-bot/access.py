#!/bin/env python3
import datetime
import sys
import time
from typing import List
from container.containers import Container
from logger.logger_director import ILoggerDirector
from presence_bot_service import IPresenceBotService
from settings.presence_bot_settings import IPresenceBotSettings
from dependency_injector.wiring import Provide, inject


@inject
def main(
        argv: List[str],
        presence_bot_service: IPresenceBotService = Provide[Container.PresenceBotService],
        logging_director: ILoggerDirector = Provide[Container.LoggingDirector],
        settings: IPresenceBotSettings = Provide[Container.Settings]
):
    logger = logging_director.construct_logger(__name__)
    logger.debug("Importing settings...")

    logger.debug("Running presence bot...")
    while True:
        logger.debug('Triggering presence-bot cycle')
        presence_bot_service.trigger_presence_bot(datetime.date.today())

        logger.debug('Sleeping for %d seconds', settings.detectionCycleIntervalSeconds)
        time.sleep(settings.detectionCycleIntervalSeconds)


if __name__ == "__main__":
    container = Container()
    container.wire(modules=[__name__])
    main(sys.argv)
