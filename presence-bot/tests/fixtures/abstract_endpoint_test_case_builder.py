import uuid
from abc import ABC, abstractmethod
from http import HTTPStatus
from typing import Optional, Any, Dict, Final

import orjson
from assertpy import assert_that
from cloudevents.http import CloudEvent
from requests import Response

from exceptions.abstract_not_implemented_exception import AbstractNotImplementedException
from messaging.dtos.cloud_event_schema import CloudEventSchema
from settings.api_settings import IApiSettings, ApiSettings
from tests.fixtures.bdd_style_test import BddStyleTest
from tests.fixtures.webserver_fixture import WebserverFixture


class AbstractEndpointTestCaseBuilder(ABC, BddStyleTest['AbstractEndpointTestCaseBuilder']):
    __API_KEY_HEADER_KEY: Final[str] = 'dapr-api-token'
    _webserver_fixture: WebserverFixture = None
    _request_headers: Dict[str, str] = {}
    _request_payload: str = ''

    def __init__(self, webserver_fixture: WebserverFixture):
        self._webserver_fixture = webserver_fixture

    def __enter__(self):
        pass

    def __exit__(self, *args, **kwargs):
        self._webserver_fixture.__exit__()

    @abstractmethod
    def when_issuing_get_request(self) -> 'AbstractEndpointTestCaseBuilder':
        raise AbstractNotImplementedException()

    @abstractmethod
    def when_issuing_post_request(self) -> 'AbstractEndpointTestCaseBuilder':
        raise AbstractNotImplementedException()

    @property
    @abstractmethod
    def _http_response(self) -> Response:
        raise AbstractNotImplementedException()

    def given_api_key_authentication(self, api_key: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        return self.__with_api_settings(ApiSettings(
            api_key,
            self.__API_KEY_HEADER_KEY
        ))

    def with_api_key_header(self, api_key: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        return self.with_header(self.__API_KEY_HEADER_KEY, api_key)

    def without_api_key_header(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.without_header(self.__API_KEY_HEADER_KEY)

    def with_payload(self, payload: str) -> 'AbstractEndpointTestCaseBuilder':
        self._request_payload = payload
        return self

    def then_response_has_status_code(self, status_code: HTTPStatus) -> 'AbstractEndpointTestCaseBuilder':
        self._assert_response_has_status_code(self._http_response, status_code)
        return self

    def then_response_forbidden(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.FORBIDDEN)

    def then_response_ok(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.OK)

    def then_response_no_content(self) -> 'AbstractEndpointTestCaseBuilder':
        return self.then_response_has_status_code(HTTPStatus.NO_CONTENT)

    def then_response_payload_equals(self, payload: Any):
        response_payload = orjson.loads(self._http_response.text)
        assert_that(response_payload).is_equal_to(payload)

    def with_header(self, key: str, value: Optional[str]) -> 'AbstractEndpointTestCaseBuilder':
        self._request_headers[key] = value
        return self

    def without_header(self, key: str) -> 'AbstractEndpointTestCaseBuilder':
        if key in self._request_headers:
            self._request_headers.pop(key)
        return self

    @staticmethod
    def _assert_response_has_status_code(response: Response, status_code: HTTPStatus):
        assert_that(response).is_not_none()
        assert_that(response.status_code).is_equal_to(status_code)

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
