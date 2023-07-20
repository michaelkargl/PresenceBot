import logging
import os

import mediatr
from dependency_injector import containers, providers

from logger.logger_builder import LoggerBuilder
from logger.stdout_logger_configurator import StdoutLoggerConfigurator
from logger.stdout_logger_factory import StdoutLoggerFactory
from messaging.employee_count_message_builder import EmployeeCountMessageBuilder
from messaging.http_messaging_service import HttpMessagingService
from messaging.logging_messaging_service import LoggingMessagingService
from presence_bot_service import PresenceBotService
from settings.settings import import_settings

def _load_settings():
    _project_root = os.path.dirname(os.path.dirname(__file__))
    _settings_path = os.path.join(_project_root, '.secrets/presence-bot_secrets.json')
    return import_settings(_settings_path)

def get_messenger_api_enabled_string() -> str:
    """
    This method returns a string to be used in conditional dynamic service registrations
    I.e: If string "A" is returned Service A is registered
         If string "B" is returned Service B is registered
    :return:
        "true": if value was configured boolean True
        "false" if value was configured boolean False
    """
    enabled = Container.Settings().messenger_api_enabled
    return str(enabled).lower()

# TODO #17: create modular dependency management
class Container(containers.DeclarativeContainer):
    # register any module here that takes use of the @inject attribute
    wiring_config = containers.WiringConfiguration(modules=[
        "application",
        "presentation.controllers.presence_controller",
        "presentation.controllers.dapr_controller",
        "presentation.auth.ApiKeyAuthentication",
        "use_cases.presence_cycle_command_handler",
        'tests.fixtures.abstract_endpoint_test_case_builder'
    ])

    ILoggerFactory = providers.Singleton(
        StdoutLoggerFactory,
        logger_builder=LoggerBuilder(StdoutLoggerConfigurator(logging.DEBUG))
    )
    Mediator = providers.Factory(mediatr.Mediator)
    Settings = providers.Object(_load_settings())
    PresenceMessageV1SubscriptionSettings = providers.Object(Settings().presence_message_v1_subscription)
    IApiSettings = providers.Object(Settings().api_settings)

    EmployeeCountMessageBuilder = providers.Factory(EmployeeCountMessageBuilder)

    _HttpMessagingService = providers.Factory(
        HttpMessagingService,
        settings=Settings,
        logger=ILoggerFactory().create(HttpMessagingService.__name__)
    )
    _LoggingMessagingService = providers.Factory(
        LoggingMessagingService,
        logger=ILoggerFactory().create(LoggingMessagingService.__name__)
    )
    MessagingService = providers.Selector(
        get_messenger_api_enabled_string,
        true=_HttpMessagingService,
        false=_LoggingMessagingService
    )

    # TODO #18: Migrate to transient service
    PresenceBotService = providers.Singleton(
        PresenceBotService,
        logger=ILoggerFactory().create(PresenceBotService.__name__),
        messaging_service=MessagingService,
        message_builder=EmployeeCountMessageBuilder
    )
