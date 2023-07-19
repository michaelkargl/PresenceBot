import base64

import orjson
from marshmallow import Schema, fields, post_load, EXCLUDE, validate
from typing import Any, Dict, Optional, Final, Union
from cloudevents.http import CloudEvent
from cloudevents.conversion import to_json

from exceptions.unsupported_payload_exception import UnsupportedPayloadException


class CloudEventSchema(Schema):
    """
    Represents a CloudEvent object according to the JSON specification
    @see https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md#required-attributes
    """

    class Meta:
        unknown = EXCLUDE  # Ignore unknown fields

    __CLOUD_EVENT_DATA_KEY: Final[str] = 'data'
    __CLOUD_EVENT_BASE64_DATA_KEY: Final[str] = 'base64_data'

    # Required properties
    id = fields.Str(required=True, validate=validate.Length(min=1))
    source = fields.Str(required=True, validate=validate.Length(min=1))
    specversion = fields.Str(required=True, validate=validate.Length(min=1))
    type = fields.Str(required=True, validate=validate.Length(min=1))

    # Optional properties
    datacontenttype = fields.Str(required=False, validate=validate.Length(min=1))
    data = fields.Raw()
    # RFC3339 Timestamp
    time = fields.Str(required=False)

    def dumps(self, event: CloudEvent, *args, **kwargs) -> str:
        return to_json(event)

    @post_load()
    def _to_object(self, event_dict: Dict, **_kwargs):
        print(f'Converting to CloudEvent: {event_dict}')
        # data is not a cloud event attribute but a separate field, therefore we extract it
        data = self.__extract_data(event_dict)
        return CloudEvent(event_dict, data)

    @staticmethod
    def _build_unsupported_payload_error_message() -> str:
        return f'Payload is not a valid json object.'

    @staticmethod
    def __raise_unsupported_payload_exception() -> None:
        message = CloudEventSchema._build_unsupported_payload_error_message()
        raise UnsupportedPayloadException(message)

    @staticmethod
    def __extract_data(event: Dict[str, Any]) -> Optional[Any]:
        """
        Extracts cloud event data from the dictionary projection of a Cloud Event object.
        It is assumes to find utf-8 encoded strings in either string or byte form.
        By extracting the provided dictionary is mutated in place.

        :param event: dictionary projection of a CloudEvent object (**cloud_event)
        :returns The payload as-is or a utf-8 string representation of the provided bytes array
        """

        if not CloudEventSchema.__CLOUD_EVENT_DATA_KEY in event:
            return None

        data = event.pop(CloudEventSchema.__CLOUD_EVENT_DATA_KEY)
        if not CloudEventSchema.__is_json(data):
            CloudEventSchema.__raise_unsupported_payload_exception()

        return data

    @staticmethod
    def __is_json(data: Any) -> bool:
        if CloudEventSchema.__is_json_primitive(data):
            return True

        try:
            orjson.loads(data)
            return True
        except orjson.JSONDecodeError:
            return False

    @staticmethod
    def __is_json_primitive(data: Any):
        """
        :param data: The payload to analyze
        :return: True if it is a primitive json payload (1, "string", true)
        """
        return isinstance(data, int) \
            or isinstance(data, bool)
