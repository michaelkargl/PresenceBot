from typing import Any
from unittest import TestCase
from assertpy import assert_that
from cloudevents.http import CloudEvent
from parameterized import parameterized

from messaging.dtos.cloud_event_schema import CloudEventSchema


class TestCloudEventSchema(TestCase):

    # parameterized works only if executing the entire suit
    @parameterized.expand([
        None,
        {"hello": "cloudevent"},
        "0-118999-88-1-99-9919-725-3",
        6
    ])
    def test_serializes_and_parses_cloud_events(self, event_data: Any):
        expected_event = self._build_cloud_event(event_data)
        json_data = self.__to_json(expected_event)
        actual_event = self.__load_cloud_event(json_data)

        self.__assert_equal(expected_event, actual_event)
        assert_that(event_data).is_equal_to(actual_event.data)

    @staticmethod
    def _build_cloud_event(data: Any) -> CloudEvent:
        return CloudEvent(dict(
            id="dummy_id",
            type="com.test.dummy_type_1",
            source="https://test.com/dummy-producer",
            specversion="1.0",
            datacontenttype="application/json"
        ), data)

    @staticmethod
    def __load_cloud_event(json_string: str) -> CloudEvent:
        return CloudEventSchema().loads(json_string)

    @staticmethod
    def __to_json(cloud_event: CloudEvent) -> str:
        return CloudEventSchema().dumps(cloud_event)

    @staticmethod
    def __assert_equal(expected: CloudEvent, actual: CloudEvent):
        # property key order is not guaranteed which hinders reliable assertion
        actual_dict = sorted(vars(actual))
        expected_dict = sorted(vars(expected))
        assert_that(actual_dict).is_equal_to(expected_dict)
