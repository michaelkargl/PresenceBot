from flask import Flask, redirect
from flask_smorest import Api
from mediatr import Mediator

from container.containers import Container
from presentation.controllers.PresenceController import blueprint as presence_blueprint


def _register_controllers(api: Api):
    api.register_blueprint(presence_blueprint)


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


def _create_api(application: Flask) -> Api:
    application.config['API_TITLE'] = 'PresenceBot API'
    application.config['API_VERSION'] = 'V1'
    application.config['OPENAPI_VERSION'] = '3.0.2'
    application.config['OPENAPI_URL_PREFIX'] = '/'
    application.config['OPENAPI_JSON_PATH'] = 'openapi.json'
    application.config['OPENAPI_SWAGGER_UI_PATH'] = '/swagger'
    application.config['OPENAPI_SWAGGER_UI_URL'] = 'https://cdn.jsdelivr.net/npm/swagger-ui-dist/'
    # https://swagger.io/docs/specification/authentication/api-keys/
    application.config['API_SPEC_OPTIONS'] = {
        "components": {
            "securitySchemes": {
                "ApiKeyAuth": {
                    "type": "apiKey",
                    "in": "header",
                    "name": "X-API-Key"
                }
            }
        },
    }
    return Api(application)


app = _create_application();
api = _create_api(app)
_register_controllers(api)


@app.route('/', methods=['GET'])
def index():
    return redirect(presence_blueprint.url_prefix)
