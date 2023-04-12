import logging
import os

import mediatr
from dependency_injector import containers, providers
from settings.settings import import_settings
from logger.logger_builder import LoggerBuilder
from logger.stdout_logger_factory import StdoutLoggerFactory
from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from messaging.http_messaging_service import HttpMessagingService
from presence_bot_service import PresenceBotService
from messaging.employee_count_message_builder import EmployeeCountMessageBuilder


def _load_settings():
    _project_root = os.path.dirname(os.path.dirname(__file__))
    _settings_path = os.path.join(_project_root, '.secrets/presence-bot_secrets.json')
    return import_settings(_settings_path)


# TODO #17: create modular dependency management
class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(modules=[
        "presentation.controllers.PresenceController",
        "presentation.auth.ApiKeyAuthentication",
        "use_cases.presence_cycle_command_handler"
    ])

    LoggerFactory = providers.Singleton(
        StdoutLoggerFactory,
        logger_builder=LoggerBuilder(StdoutLoggerConfigurator(logging.DEBUG))
    )
    Mediator = providers.Factory(mediatr.Mediator)
    Settings = providers.Object(_load_settings())
    EmployeeCountMessageBuilder = providers.Factory(EmployeeCountMessageBuilder)
    HttpMessagingService = providers.Factory(
        HttpMessagingService,
        settings=Settings,
        logger=LoggerFactory().create(HttpMessagingService.__name__)
    )
    # TODO #18: Migrate to transient service
    PresenceBotService = providers.Singleton(
        PresenceBotService,
        logger=LoggerFactory().create(PresenceBotService.__name__),
        messaging_service=HttpMessagingService,
        message_builder=EmployeeCountMessageBuilder
    )
