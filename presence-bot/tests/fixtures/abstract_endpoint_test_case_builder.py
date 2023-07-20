import uuid
from abc import ABC
from http import HTTPStatus
from logging import Logger
from typing import Optional, Any, Dict, Final, Union

import orjson
from assertpy import assert_that
from cloudevents.http import CloudEvent
from dependency_injector.wiring import Provide, inject
from requests import Response

from logger.logger_factory import ILoggerFactory
from messaging.dtos.cloud_event_schema import CloudEventSchema
from settings.api_settings import IApiSettings, ApiSettings
from tests.fixtures.bdd_style_test import BddStyleTest
from tests.fixtures.webserver_fixture import WebserverFixture


class AbstractEndpointTestCaseBuilder(ABC, BddStyleTest['AbstractEndpointTestCaseBuilder']):
    __API_KEY_HEADER_KEY: Final[str] = 'dapr-api-token'
    __endpoint_path: Final[str]
    __logger: Final[Logger]
    __request_headers: Dict[str, str] = {}
    __request_payload: str = ''
    _webserver_fixture: WebserverFixture = None
    _http_response: Optional[Response] = None

    def __init__(self,
                 webserver_fixture: WebserverFixture,
                 endpoint_base_path: str,
                 logger_factory: ILoggerFactory = Provide[ILoggerFactory.__name__]):
        self._webserver_fixture = webserver_fixture
        self.__endpoint_path = endpoint_base_path
        self.__logger = logger_factory.create(AbstractEndpointTestCaseBuilder.__name__)

    def __enter__(self):
        pass

    def __exit__(self, *args, **kwargs):
        self._webserver_fixture.__exit__()

    def when_issuing_get_request(self) -> 'AbstractEndpointTestCaseBuilder':
        self.__logger.debug('GET %s: %s', self.__endpoint_path, self.__request_payload)
        self._http_response = self._webserver_fixture.client.get(
            self.__endpoint_path,
            content_type='application/json',
            headers=self.__request_headers
        )
        return self

    def when_issuing_post_request(self) -> 'AbstractEndpointTestCaseBuilder':
        self.__logger.debug('POST %s: %s', self.__endpoint_path, self.__request_payload)
        self._http_response = self._webserver_fixture.client.post(
            self.__endpoint_path,
            headers=self.__request_headers,
            data=self.__request_payload,
            content_type='application/json'
        )
        return self

    def given_api_key_authentication(self, api_key: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        return self.__with_api_settings(ApiSettings(
            api_key,
            self.__API_KEY_HEADER_KEY
        ))

    def with_api_key_header(self, api_key: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        return self.with_header(self.__API_KEY_HEADER_KEY, api_key)

    def without_api_key_header(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.without_header(self.__API_KEY_HEADER_KEY)

    def with_payload(self, payload: Union[str, bytes]) -> 'AbstractEndpointTestCaseBuilder':
        self.__request_payload = payload
        return self

    def then_response_has_status_code(self, status_code: HTTPStatus) -> 'AbstractEndpointTestCaseBuilder':
        assert_that(self._http_response).is_not_none()
        assert_that(self._http_response.status_code).is_equal_to(status_code)
        return self

    def then_response_forbidden(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.FORBIDDEN)

    def then_response_ok(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.OK)

    def then_response_no_content(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.NO_CONTENT)

    def then_response_payload_equals(self, payload: Any) -> 'AbstractEndpointTestCaseBuilder':
        response_payload = orjson.loads(self._http_response.text)
        assert_that(response_payload).is_equal_to(payload)

    def with_header(self, key: str, value: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        self.__request_headers[key] = value
        return self

    def without_header(self, key: str) -> 'AbstractEndpointTestCaseBuilder':
        if key in self.__request_headers:
            self.__request_headers.pop(key)
        return self

    @staticmethod
    def _build_cloud_event_payload(data: Any) -> str:
        event = CloudEvent(dict(
            id=f"{uuid.uuid4()}",
            type="com.test.dummy_type_1",
            source=AbstractEndpointTestCaseBuilder.__name__,
            specversion="1.0",
            datacontenttype="application/json"
        ), data)
        return CloudEventSchema().dumps(event)

    def __with_api_settings(self, api_settings: IApiSettings) -> 'AbstractEndpointTestCaseBuilder':
        self._webserver_fixture.container.IApiSettings.override(api_settings)
        return self
