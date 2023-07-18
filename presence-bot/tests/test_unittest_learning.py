from typing import Any
from unittest import TestCase

from assertpy import assert_that
from cloudevents.http import CloudEvent
from parameterized import parameterized


class TestUnittest(TestCase):

    @parameterized.expand([
        (1, 1, True),
        (0, 1, False),
        ({"apple": "green", "banana": "yellow"}, {"apple": "green", "banana": "yellow"}, True),
        ({"apple": "green", "banana": "yellow"}, {"banana": "yellow", "apple": "green"}, True),
        ({"banana": "yellow"}, {"banana": "yellow", "apple": "green"}, False),
        ({"apple": "green", "banana": "yellow"}, {"apple": "green"}, False),
        (None, {"banana": "yellow", "apple": "green"}, False),
        ({"apple": "green", "banana": "yellow"}, None, False)
    ])
    def test__is_equal_to(self, left: Any, right: Any, expected: bool):
        if expected:
            assert_that(left).is_equal_to(right)
        else:
            assert_that(left).is_not_equal_to(right)
