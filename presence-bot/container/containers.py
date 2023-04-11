import logging
import os

import mediatr
from dependency_injector import containers, providers
from services.HelloContainer import HelloContainer
from settings.settings import import_settings
from use_cases.hello_query_handler import HelloQueryHandler
from access_system.api_central_access_system import ApiCentralAccessSystem
from logger.logger_builder import LoggerBuilder
from logger.logger_director import LoggerDirector
from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from access_system.central_access_system_retry_decorator import CentralAccessSystemRetryDecorator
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
        "controllers.PresenceController",
        "presentation.auth.ApiKeyAuthentication"
    ])

    LoggingDirector = providers.Singleton(
        LoggerDirector,
        logger_builder=LoggerBuilder(StdoutLoggerConfigurator(logging.DEBUG))
    )
    Mediator = providers.Factory(mediatr.Mediator)
    Settings = providers.Object(_load_settings())
    HelloContainer = providers.Factory(HelloContainer, mediator=Mediator)
    ApiCentralAccessSystem = providers.Factory(ApiCentralAccessSystem, settings=Settings)
    EmployeeCountMessageBuilder = providers.Factory(EmployeeCountMessageBuilder)
    CentralAccessSystemRetryDecorator = providers.Factory(
        CentralAccessSystemRetryDecorator,
        settings=Settings,
        accessSystem=ApiCentralAccessSystem
    )
    HttpMessagingService = providers.Factory(
        HttpMessagingService,
        settings=Settings,
        logger=LoggingDirector().construct_logger(HttpMessagingService.__name__)
    )
    PresenceBotService = providers.Factory(
        PresenceBotService,
        logger=LoggingDirector().construct_logger(PresenceBotService.__name__),
        messaging_service=HttpMessagingService,
        access_system=CentralAccessSystemRetryDecorator,
        message_builder=EmployeeCountMessageBuilder
    )

    def __init__(self):
        self.Mediator.register_handler(HelloQueryHandler)
