from typing import Final

from dependency_injector.wiring import Provide, inject
from flask import Flask, redirect
from flask_smorest import Api
from mediatr import Mediator
from container.containers import Container
from logger.logger_factory import ILoggerFactory
from presentation.controllers.presence_controller import blueprint as presence_blueprint
from presentation.controllers.dapr_controller import blueprint as dapr_blueprint
from settings.api_settings import IApiSettings

OPENAPI_SWAGGER_UI_PATH: Final[str] = '/swagger'
API_KEY_HEADER_NAME = 'dapr-api-token'


def _register_controllers(api: Api):
    api.register_blueprint(presence_blueprint)
    api.register_blueprint(dapr_blueprint)


def _setup_dependency_injection(application):
    application.container = Container()
    return application.container


def _register_usecases(mediator: Mediator):
    from use_cases.presence_cycle_command_handler import PresenceCycleCommandHandler
    mediator.register_handler(PresenceCycleCommandHandler)


def _create_application() -> Flask:
    application = Flask(__name__)
    _setup_dependency_injection(application)
    _register_usecases(application.container.Mediator())
    return application


@inject
def _create_api(application: Flask, api_settings: IApiSettings = Provide[IApiSettings.__name__]) -> Api:
    application.config['API_TITLE'] = 'PresenceBot API'
    application.config['API_VERSION'] = 'V1'
    application.config['OPENAPI_VERSION'] = '3.0.2'
    application.config['OPENAPI_URL_PREFIX'] = '/'
    application.config['OPENAPI_JSON_PATH'] = 'openapi.json'
    application.config['OPENAPI_SWAGGER_UI_PATH'] = OPENAPI_SWAGGER_UI_PATH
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
