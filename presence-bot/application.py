from flask import Flask, redirect
from container.containers import Container
from controllers.PresenceController import presence


def _register_controllers(application: Flask):
    application.register_blueprint(presence)


def _setup_dependency_injection(application):
    application.container = Container()


def _create_application() -> Flask:
    application = Flask(__name__)
    _setup_dependency_injection(application)
    _register_controllers(application)

    return application


app = _create_application()


@app.route('/', methods=['GET'])
def index():
    return redirect(presence.url_prefix)
