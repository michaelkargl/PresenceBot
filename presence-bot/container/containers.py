import os

import mediatr
from dependency_injector import containers, providers

from services.HelloContainer import HelloContainer
from settings.settings import import_settings
from use_cases.hello_query_handler import HelloQueryHandler


def _load_settings():
    _project_root = os.path.dirname(os.path.dirname(__file__))
    _settings_path = os.path.join(_project_root, '.secrets/presence-bot_secrets.json')
    return import_settings(_settings_path)


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(modules=[
        "controllers.PresenceController",
        "presentation.auth.ApiKeyAuthentication"
    ])

    Mediator = providers.Factory(mediatr.Mediator)
    Settings = providers.Object(_load_settings())
    HelloContainer = providers.Factory(
        HelloContainer,
        mediator=Mediator
    )

    def __init__(self):
        self.Mediator.register_handler(HelloQueryHandler)


if __name__ == "__main__":
    container = Container()
    url = container.config.PresenceBot.DetectionCycleIntervalSeconds()
    print(url)
    container.HelloContainer().do_work()
