from http import HTTPStatus
import json
from datetime import date
from http.client import HTTPConnection
from settings.api_settings import IPresenceApiSettings
from access_system.central_access_system import ICentralAccessSystem


class ApiCentralAccessSystem(ICentralAccessSystem):
    _http_connection: HTTPConnection = None;
    _settings: IPresenceApiSettings = None;
    
    def __init__(self, http_connection: HTTPConnection, settings: IPresenceApiSettings):
        self._http_connection = http_connection;
        self._settings = settings;

    def getEmployeeCount(self, date: date) -> int:
        ''' Tries to fetch employee count from external APIs.
            
            Input date: date to retrieve the employee count for

            Returns: Positive count on success. Negative on error.
        '''
        method = self._settings.presence_api_endpoint_get_employee_count;
        
        # print("Invoking GET method {0} on connection {1} with port {2}..".format(
        #     method,
        #     self._http_connection.host,
        #     self._http_connection.port
        # ));

        try:
            # auto connects on request
            self._http_connection.request("GET", method);

            response = self._http_connection.getresponse();
            result = response.read().decode('utf-8');
        finally:
            self._http_connection.close();

        return json.loads(result) if response.status == HTTPStatus.OK.value else -1;
        # return json.loads(result);
