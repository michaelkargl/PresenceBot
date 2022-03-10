import json
from datetime import date
from flask import Flask
from flask.typing import GenericException
from werkzeug import exceptions
from werkzeug.exceptions import HTTPException
from access_system.central_access_system import ICentralAccessSystem
from settings.settings import import_settings
from access_system.random_central_access_system import RandomCentralAccessSystem
from access_system.dom_genius_service import DomGeniusService;
from exceptions.connection_timeout_error import ConnectionTimeoutException

_settings = import_settings('/run/secrets/presence_api_secrets')

_access_system: ICentralAccessSystem = RandomCentralAccessSystem(0, 30);
# _access_system: ICentralAccessSystem = DomGeniusService(_settings);

app = Flask(__name__);

@app.route('/presence')
def presence():
    count = _access_system.getEmployeeCount(date.today());
    return json.dumps(count);   

@app.route('/presence/random')
def health():
    count = RandomCentralAccessSystem(0, 30).getEmployeeCount(date.today());
    return json.dumps(count);

@app.errorhandler(HTTPException)
def handle_http_exception(exception: HTTPException):
    return (exception.description, exception.code);

@app.errorhandler(Exception)
def handle_http_exception(exception: Exception):
    return (str(exception), 500);