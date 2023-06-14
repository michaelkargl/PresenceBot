from http import HTTPStatus
from typing import Optional
from flask import Response
from settings.presence_message_v1_subscription_settings import PresenceMessageV1SubscriptionSettings
from tests.fixtures.abstract_endpoint_test_case_builder import AbstractEndpointTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture
from presentation.controllers.dapr_controller import blueprint as dapr_blueprint
from assertpy import assert_that


class DaprSubscribeControllerTestCaseBuilder(AbstractEndpointTestCaseBuilder):
    __response: Optional[Response] = None

    def __init__(self, webserver_fixture: WebserverFixture):
        super().__init__(webserver_fixture)

    def when_issuing_get_request(self):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        self.__response = self._webserver_fixture.client.get(
            f"{dapr_blueprint.url_prefix}/subscribe",
            content_type='application/json',
            headers=self._request_headers
        )
        return self

    def when_issuing_post_request(self):
        raise NotImplementedError()

    def then_response_has_status_code(self, status_code: HTTPStatus):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        self._assert_response_has_status_code(self.__response, status_code)
        return self

    def with_presence_message_v1_subscription_enabled(self, enabled: bool):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        return self.__with_presence_message_v1_subscription_settings(PresenceMessageV1SubscriptionSettings(
            enabled=enabled,
            pub_sub_name="dummy_pub_sub",
            endpoint_route="dummy_endpoint",
            topic="dummy_topic"
        ))

    def then_response_has_subscriptions(self, count: int):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        assert_that(self.__response).is_not_none()
        assert_that(len(self.__response.json)).is_equal_to(count)
        return self

    def __with_presence_message_v1_subscription_settings(self, settings: PresenceMessageV1SubscriptionSettings):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        self._webserver_fixture.container.PresenceMessageV1SubscriptionSettings.override(settings)
        return self
