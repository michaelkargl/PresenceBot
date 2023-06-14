from typing import Any
from unittest import TestCase
from assertpy import assert_that
from cloudevents.http import CloudEvent
from cloudevents.conversion import to_json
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
    def test_parse_cloud_event(self, event_data: Any):
        expected_event = self._build_cloud_event(event_data)
        json_data = to_json(expected_event).decode('utf-8')
        actual_event = self._load_cloud_event(json_data)

        self._assert_equal(expected_event, actual_event)
        assert_that(event_data).is_equal_to(actual_event.data)

    @staticmethod
    def _build_cloud_event(data: Any) -> CloudEvent:
        return CloudEvent(dict(
            id="dummy_id",
            type="com.test.dummy_type_1",
            source="https://test.com/dummy-producer",
            specversion="1.0",
            datacontenttype="application/json"
        ), data);

    @staticmethod
    def _load_cloud_event(json_string: str) -> CloudEvent:
        return CloudEventSchema().loads(json_string)

    @staticmethod
    def _assert_equal(expected: CloudEvent, actual: CloudEvent):
        # property key order is not guaranteed which hinders reliable assertion
        actual_dict = sorted(vars(actual))
        expected_dict = sorted(vars(expected))
        assert_that(actual_dict).is_equal_to(expected_dict)
