from http import HTTPStatus
from typing import Optional, Final
from unittest import TestCase
from parameterized import parameterized

from tests.fixtures.dapr_subscribe_controller_test_case_builder import DaprSubscribeControllerTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture

class TestDaprController(TestCase):
    __ENABLED: Final[bool] = True
    __DISABLED: Final[bool] = False
    __API_KEY: Final[str] = 'correct_api_key'
    __test_case_builder: DaprSubscribeControllerTestCaseBuilder

    def setUp(self) -> None:
        self.__test_case_builder = DaprSubscribeControllerTestCaseBuilder(WebserverFixture())

    def tearDown(self) -> None:
        self.__test_case_builder.__exit__()

    @parameterized.expand([
        # parameterized works only if executing the entire test class
        None,
        '',
        '65b5d43a-2dd5-4664-96f4-fd3709f244b6'
    ])
    def test_get_subscribe__given_wrong_api_key__forbidden(self, wrong_api_key: Optional[str] = None):
        self.__test_caseAbstractEndpointTestCaseBuilder_builder \
            .with_api_key_header(wrong_api_key) \
            .when_issuing_get_request() \
            .then_response_has_status_code(HTTPStatus.FORBIDDEN)

    def test_get_subscribe__ok(self):
        self.__test_case_builder \
            .given_api_key_authentication(self.__API_KEY) \
            .with_api_key_header(self.__API_KEY) \
            .when_issuing_get_request() \
            .then_response_has_status_code(HTTPStatus.OK)

    @parameterized.expand([
        # parameterized works only if executing the entire test class
        (__ENABLED, 1),
        (__DISABLED, 0)
    ])
    def test_get_subscribe__includes_enabled_subscriptions_only(
            self,
            enabled: bool,
            expected_subscription_count: int
    ):
        self.__test_case_builder \
            .given_api_key_authentication(self.__API_KEY) \
            .with_presence_message_v1_subscription_enabled(enabled) \
            .with_api_key_header(self.__API_KEY) \
            .when_issuing_get_request() \
            .then_response_has_subscriptions(expected_subscription_count)
