from typing import Optional, Final

from messaging.messaging_service import IMessagingService
from presentation.controllers.presence_controller import BLUEPRINT as PRESENCE_BLUEPRINT
from settings.api_settings import IApiSettings
from tests.fixtures.abstract_endpoint_test_case_builder import AbstractEndpointTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture

_PRESENCE_ENDPOINT_PATH: Final[str] = f"{PRESENCE_BLUEPRINT.url_prefix}/"


class PresenceControllerTestCaseBuilder(AbstractEndpointTestCaseBuilder):
    __api_settings: Optional[IApiSettings] = None

    def __init__(self, webserver_fixture: WebserverFixture):
        logger = webserver_fixture.resolve_logger(PresenceControllerTestCaseBuilder.__name__)
        super().__init__(
            webserver_fixture,
            _PRESENCE_ENDPOINT_PATH,
            logger
        )

    def with_presence_message_payload(self, presence_count: int) -> 'PresenceControllerTestCaseBuilder':
        payload = self._build_cloud_event_payload(presence_count)
        return self.with_payload(payload)

    def given_messaging_service(self, messaging_service: IMessagingService) -> 'PresenceControllerTestCaseBuilder':
        self._webserver_fixture.container.MessagingService.override(messaging_service)
        return self
