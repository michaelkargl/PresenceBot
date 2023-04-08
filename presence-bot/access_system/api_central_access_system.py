import json
from datetime import date
from http import HTTPStatus
from http.client import HTTPConnection, HTTPResponse

import requests
from requests import Response

from access_system.central_access_system import ICentralAccessSystem
from settings.api_settings import IPresenceApiSettings


class ApiCentralAccessSystem(ICentralAccessSystem):
    _http_connection: HTTPConnection = None
    _settings: IPresenceApiSettings = None

    def __init__(self, settings: IPresenceApiSettings):
        self._settings = settings

    def getEmployeeCount(self, date: date) -> int:
        url = self._settings.presence_api_endpoint_get_employee_count
        print("Invoking GET method {0}..".format(url))

        response: Response = requests.get(url=url)
        return json.loads(response.text) \
            if response.status_code == HTTPStatus.OK \
            else -1
