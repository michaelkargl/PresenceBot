from typing import Final
from dependency_injector.wiring import Provide, inject
from flask import Flask, redirect
from flask_smorest import Api
from mediatr import Mediator
from container.containers import Container
from logger.logger_factory import ILoggerFactory
from presence_app import PresenceApp
from presentation.controllers.presence_controller import BLUEPRINT as PRESENCE_BLUEPRINT
from presentation.controllers.dapr_controller import BLUEPRINT as DAPR_BLUEPRINT
from settings.api_settings import IApiSettings

# TODO: move this into api settings analogue to api_settings.api_key_header
OPENAPI_SWAGGER_UI_PATH: Final[str] = '/swagger'


def _register_controllers(api: Api):
    api.register_blueprint(PRESENCE_BLUEPRINT)
    api.register_blueprint(DAPR_BLUEPRINT)


def _register_usecases(mediator: Mediator):
    from use_cases.presence_cycle_command_handler import PresenceCycleCommandHandler
    mediator.register_handler(PresenceCycleCommandHandler)


def _setup_dependency_injection():
    container = Container()
    _register_usecases(container.Mediator())
    return container


def _create_application() -> Flask:
    container = _setup_dependency_injection()
    application = PresenceApp(__name__, container)
    return application


@inject
def _create_api(application: Flask, api_settings: IApiSettings = Provide[IApiSettings.__name__]) -> Api:
    application.config['API_TITLE'] = 'PresenceBot API'
    application.config['API_VERSION'] = 'V1'
    application.config['OPENAPI_VERSION'] = '3.0.2'
    application.config['OPENAPI_URL_PREFIX'] = '/'
    application.config['OPENAPI_JSON_PATH'] = 'openapi.json'
    application.config['OPENAPI_SWAGGER_UI_PATH'] = api_settings.openapi_ui_path
    application.config['OPENAPI_SWAGGER_UI_URL'] = 'https://cdn.jsdelivr.net/npm/swagger-ui-dist/'
    # https://swagger.io/docs/specification/authentication/api-keys/
    application.config['API_SPEC_OPTIONS'] = {
        "components": {
            "securitySchemes": {
                "ApiKeyAuth": {
                    "type": "apiKey",
                    "in": "header",
                    "name": api_settings.api_key_header
                }
            }
        },
    }
    return Api(application)


webApp = _create_application()
webApi = _create_api(webApp)
_register_controllers(webApi)


@webApp.route('/', methods=['GET'])
@inject
def index(logger_factory: ILoggerFactory = Provide[ILoggerFactory.__name__]):
    logger_factory.create(index.__name__).debug('Redirecting...')
    return redirect(OPENAPI_SWAGGER_UI_PATH)
