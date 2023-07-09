from typing import Final, Optional
from unittest import TestCase

from parameterized import parameterized

from tests.fixtures.dapr_subscribe_controller_test_case_builder import DaprSubscribeControllerTestCaseBuilder
from tests.fixtures.webserver_fixture import WebserverFixture
from presentation.auth.ApiKeyAuthentication import \
    _compose_error_object, \
    API_KEY_NOT_FOUND_ERROR_MESSAGE, \
    INVALID_API_KEY_PROVIDED_ERROR_MESSAGE


class TestApiKeyAuthentication(TestCase):
    __API_KEY: Final[str] = 'correct_api_key'
    __test_case_builder: DaprSubscribeControllerTestCaseBuilder

    def setUp(self) -> None:
        self.__test_case_builder = DaprSubscribeControllerTestCaseBuilder(WebserverFixture()) \
            .given_api_key_authentication(self.__API_KEY) \
            .with_api_key_header(self.__API_KEY)

    def tearDown(self) -> None:
        self.__test_case_builder.__exit__()

    def test_given_correct_api_key__OK(self):
        self.__test_case_builder \
            .when_issuing_get_request() \
            .then_response_ok()

    def test_given_no_api_key_header__FORBIDDEN(self):
        expected_error = _compose_error_object(API_KEY_NOT_FOUND_ERROR_MESSAGE)
        self.__test_case_builder \
            .without_api_key_header() \
            .when_issuing_get_request() \
            .then_response_forbidden() \
            .then_response_payload_equals(expected_error)

    def test_given_unknown_api_key_header__FORBIDDEN(self):
        expected_error = _compose_error_object(API_KEY_NOT_FOUND_ERROR_MESSAGE)
        self.__test_case_builder \
            .without_api_key_header() \
            .but_() \
            .with_header("X-Wrong-Api-Key-Header", "DummyKey") \
            .when_issuing_get_request() \
            .then_response_forbidden() \
            .and_() \
            .then_response_payload_equals(expected_error)

    @parameterized.expand([
        # parameterized works only if executing the entire test class
        None,
        "",
        'WrongApiKeyValue'
    ])
    def test_given_invalid_api_key__FORBIDDEN(self, invalid_api_key: Optional[str]):
        expected_error = _compose_error_object(INVALID_API_KEY_PROVIDED_ERROR_MESSAGE)
        self.__test_case_builder \
            .with_api_key_header(invalid_api_key) \
            .when_issuing_get_request() \
            .then_response_forbidden() \
            .and_() \
            .then_response_payload_equals(expected_error)
