from typing import Any, Optional
from unittest import TestCase

from assertpy import assert_that
from cloudevents.http import CloudEvent
from parameterized import parameterized

from exceptions.unsupported_payload_exception import UnsupportedPayloadException
from messaging.dtos.cloud_event_schema import CloudEventSchema


class TestCloudEventSchema(TestCase):

    # parameterized works only if executing the entire suit
    @parameterized.expand([
        None,
        '"0-118999-88-1-99-9919-725-3"',
        '{"fruit": "banana"}',
        "6"
    ])
    def test_given_json_payload_then_serializes_and_parses(self, payload: Optional[Any]):
        expected_event = self.__build_cloud_event(payload)
        json_data = self.__to_json(expected_event)
        actual_event = self.__from_json(json_data)
        assert_that(expected_event).is_equal_to(actual_event)

    # parameterized works only if executing the entire suit
    @parameterized.expand([
        "unquoted_string",
        '{"fruit": "banana"',
        {"dictionary": "value"}
    ])
    def test_given_non_json_payload_then_throws(self, payload: Optional[Any]):
        json_data = self.__build_cloud_event_json(payload)
        assert_that(self.__from_json) \
            .raises(UnsupportedPayloadException) \
            .when_called_with(json_data)

    @staticmethod
    def __build_cloud_event_json(data: Any) -> str:
        event = TestCloudEventSchema.__build_cloud_event(data)
        return TestCloudEventSchema.__to_json(event)

    @staticmethod
    def __build_cloud_event(data: Any) -> CloudEvent:
        return CloudEvent(dict(
            id="dummy_id",
            type="com.test.dummy_type_1",
            source="https://test.com/dummy-producer",
            specversion="1.0",
            datacontenttype="application/json",
            time="2023-07-18T07:57:06.168124+00:00"
        ), data)

    @staticmethod
    def __from_json(json_string: str) -> CloudEvent:
        return CloudEventSchema().loads(json_string)

    @staticmethod
    def __to_json(cloud_event: CloudEvent) -> str:
        return CloudEventSchema().dumps(cloud_event)
