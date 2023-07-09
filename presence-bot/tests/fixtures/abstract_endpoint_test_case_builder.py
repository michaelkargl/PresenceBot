import orjson
import uuid
from abc import ABC, abstractmethod
from http import HTTPStatus
from typing import Optional, Any, Dict
from assertpy import assert_that
from requests import Response
from exceptions.abstract_not_implemented_exception import AbstractNotImplementedException
from settings.api_settings import IApiSettings, ApiSettings
from tests.fixtures.webserver_fixture import WebserverFixture


class AbstractEndpointTestCaseBuilder(ABC):
    __API_KEY_HEADER_KEY = 'dapr-api-token'
    _webserver_fixture: WebserverFixture = None
    _request_headers: Dict[str, str] = {}
    _request_payload: str = ''

    def __init__(self, webserver_fixture: WebserverFixture):
        self._webserver_fixture = webserver_fixture

    def __enter__(self):
        pass

    def __exit__(self, *args, **kwargs):
        self._webserver_fixture.__exit__()

    def given_api_key_authentication(self, api_key: Optional[str]):
        """:returns WebAppTestCaseBuilder"""
        return self.__with_api_settings(ApiSettings(
            api_key,
            self.__API_KEY_HEADER_KEY
        ))

    def with_api_key_header(self, api_key: Optional[str]):
        """:returns AbstractEndpointTestCaseBuilder"""
        if api_key is None:
            return self.without_api_key_header()
        return self._with_header(self.__API_KEY_HEADER_KEY, api_key)

    def without_api_key_header(self):
        """:returns AbstractEndpointTestCaseBuilder"""
        return self._without_header(self.__API_KEY_HEADER_KEY)

    def with_payload(self, payload: str):
        """:returns AbstractEndpointTestCaseBuilder"""
        self._request_payload = payload
        return self

    @abstractmethod
    def when_issuing_get_request(self):
        """:returns builder instance for method chaining"""
        raise AbstractNotImplementedException()

    @abstractmethod
    def when_issuing_post_request(self):
        """:returns builder instance for method chaining"""
        raise AbstractNotImplementedException()

    @abstractmethod
    def then_response_has_status_code(self, status_code: HTTPStatus):
        """:returns builder instance for method chaining"""
        raise AbstractNotImplementedException()

    def _with_header(self, key: str, value: str):
        """:returns AbstractEndpointTestCaseBuilder"""
        if key is not None and value is not None:
            self._request_headers[key] = value
        return self

    def _without_header(self, key: str):
        self._request_headers.pop(key)
        return self

    @staticmethod
    def _assert_response_has_status_code(response: Response, status_code: HTTPStatus):
        assert_that(response).is_not_none()
        assert_that(response.status_code).is_equal_to(status_code)

    @staticmethod
    def _build_cloud_event_payload(data: Any) -> str:
        properties = orjson.dumps(dict(
            id=f"{uuid.uuid4()}",
            source=AbstractEndpointTestCaseBuilder.__name__,
            type="dummy_type",
            specversion="1.0",
            data=data
        ))
        return properties

    def __with_api_settings(self, api_settings: IApiSettings):
        """:returns AbstractEndpointTestCaseBuilder"""
        self._webserver_fixture.container.IApiSettings.override(api_settings)
        return self
