from assertpy import assert_that

from presentation.controllers.dapr_controller import BLUEPRINT as DAPR_BLUEPRINT
from settings.presence_message_v1_subscription_settings import PresenceMessageV1SubscriptionSettings
from tests.fixtures.abstract_endpoint_test_case_builder import AbstractEndpointTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture


class DaprSubscribeControllerTestCaseBuilder(AbstractEndpointTestCaseBuilder):
    def __init__(self, webserver_fixture: WebserverFixture):
        logger = webserver_fixture.resolve_logger(DaprSubscribeControllerTestCaseBuilder.__name__)
        super().__init__(
            webserver_fixture,
            f"{DAPR_BLUEPRINT.url_prefix}/subscribe",
            logger
        )

    def with_presence_message_v1_subscription_enabled(self, enabled: bool):
        """:returns DaprSubscribeControllerTestCaseBuilder"""
        return self.__with_presence_message_v1_subscription_settings(
            PresenceMessageV1SubscriptionSettings(
                enabled=enabled,
                pub_sub_name="dummy_pub_sub",
                endpoint_route="dummy_endpoint",
                topic="dummy_topic"
            ))

    def then_response_has_subscriptions(self, count: int) -> 'DaprSubscribeControllerTestCaseBuilder':
        assert_that(self._http_response).is_not_none()
        assert_that(len(self._http_response.json)).is_equal_to(count)
        return self

    def __with_presence_message_v1_subscription_settings(self,
                                                         settings: PresenceMessageV1SubscriptionSettings) -> 'DaprSubscribeControllerTestCaseBuilder':
        self._webserver_fixture.container.PresenceMessageV1SubscriptionSettings.override(settings)
        return self
