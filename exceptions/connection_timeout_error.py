from http import HTTPStatus
from werkzeug.exceptions import HTTPException

class ConnectionTimeoutException(HTTPException):
    code = HTTPStatus.REQUEST_TIMEOUT.value;
    description = HTTPStatus.REQUEST_TIMEOUT.phrase;
