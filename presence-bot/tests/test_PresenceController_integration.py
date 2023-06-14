from typing import Final
import uuid
from unittest.mock import Mock

from parameterized import parameterized
from http import HTTPStatus
from unittest import TestCase

from messaging.messaging_service import IMessagingService
from tests.fixtures.presence_controller_test_case_builder import PresenceControllerTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture


class TestPresenceController(TestCase):
    __DUMMY_PRESENCE_COUNT: Final[int] = 0xDEADBEEF
    __API_KEY: Final[str] = f"{uuid.uuid4()}"
    __test_case_builder: PresenceControllerTestCaseBuilder

    def setUp(self) -> None:
        self.__test_case_builder = PresenceControllerTestCaseBuilder(WebserverFixture()) \
            .given_api_key_authentication(self.__API_KEY) \
            .with_api_key_header(self.__API_KEY) \
            .with_presence_message_payload(self.__DUMMY_PRESENCE_COUNT) \
            .given_messaging_service(Mock(spec=IMessagingService))

    def tearDown(self) -> None:
        self.__test_case_builder.__exit__()
        self.__test_case_builder = None

    def test_presence_index__given_correct_api_key__no_content(self):
        self.__test_case_builder \
            .when_issuing_post_request() \
            .then_response_has_status_code(HTTPStatus.NO_CONTENT)

    def test_presence_index__given_no_api_key__forbidden(self):
        self.__test_case_builder \
            .without_api_key_header() \
            .when_issuing_post_request() \
            .then_response_has_status_code(HTTPStatus.FORBIDDEN)

    @parameterized.expand([
        # parameterized works only if executing the entire test class
        ("",),
        ("ABC",),
    ])
    def test_presence_index__given_wrong_api_key__forbidden(self, api_key: str):
        self.__test_case_builder \
            .with_api_key_header(api_key) \
            .when_issuing_post_request() \
            .then_response_has_status_code(HTTPStatus.FORBIDDEN)
