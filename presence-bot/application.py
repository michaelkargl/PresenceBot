from flask import Flask, redirect
from mediatr import Mediator

from container.containers import Container
from presentation.controllers.PresenceController import presence


def _register_controllers(application: Flask):
    application.register_blueprint(presence)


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
    _register_controllers(application)

    return application


app = _create_application()


@app.route('/', methods=['GET'])
def index():
    return redirect(presence.url_prefix)
