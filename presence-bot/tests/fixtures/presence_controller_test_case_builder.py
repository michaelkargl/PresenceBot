from http import HTTPStatus
from typing import Optional, List
from assertpy import assert_that
from requests import Response

from messaging.messaging_service import IMessagingService
from presentation.controllers.presence_controller import blueprint as presence_blueprint
from settings.api_settings import IApiSettings
from tests.fixtures.abstract_endpoint_test_case_builder import AbstractEndpointTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture


class PresenceControllerTestCaseBuilder(AbstractEndpointTestCaseBuilder):
    __api_settings: Optional[IApiSettings] = None
    __response: Optional[Response] = None

    def __init__(self, webserver_fixture: WebserverFixture):
        super().__init__(webserver_fixture)

    @property
    def _http_response(self) -> Response:
        return self.__response

    def when_issuing_get_request(self):
        raise NotImplementedError()

    def when_issuing_post_request(self) -> 'PresenceControllerTestCaseBuilder':
        print(f"Posting: {self._request_payload}")
        self.__response = self._webserver_fixture.client.post(
            f"{presence_blueprint.url_prefix}/",
            headers=self._request_headers,
            data=self._request_payload,
            content_type='application/json')
        return self

    def with_presence_message_payload(self, presence_count: int) -> 'PresenceControllerTestCaseBuilder':
        self._request_payload = self._build_cloud_event_payload(presence_count)
        return self

    def then_response_has_status_code(self, status_code: HTTPStatus) -> 'PresenceControllerTestCaseBuilder':
        assert_that(self.__response).is_not_none()
        assert_that(self.__response.status_code).is_equal_to(status_code)
        return self

    def given_messaging_service(self, messaging_service: IMessagingService) -> 'PresenceControllerTestCaseBuilder':
        self._webserver_fixture.container.MessagingService.override(messaging_service)
        return self
