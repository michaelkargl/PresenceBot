import base64
from marshmallow import Schema, fields, post_load, EXCLUDE, validate
from typing import Any, Dict, Optional, Final
from cloudevents.http import CloudEvent
from cloudevents.conversion import to_json

_CLOUD_EVENT_RAW_DATA_KEY: Final[str] = 'data'
_CLOUD_EVENT_BASE64_DATA_KEY: Final[str] = 'base64_data'


class CloudEventSchema(Schema):
    """
    Represents a CloudEvent object according to the JSON specification
    @see https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md#required-attributes
    """

    class Meta:
        unknown = EXCLUDE  # Ignore unknown fields

    # Required properties
    id = fields.Str(required=True, validate=validate.Length(min=1))
    source = fields.Str(required=True, validate=validate.Length(min=1))
    specversion = fields.Str(required=True, validate=validate.Length(min=1))
    type = fields.Str(required=True, validate=validate.Length(min=1))

    # Optional properties
    datacontenttype = fields.Str(required=False, validate=validate.Length(min=1))
    data = fields.Raw()
    data_base64 = fields.Str()
    # RFC3339 Timestamp
    time = fields.DateTime(required=False)

    def dumps(self, event: CloudEvent, *args, **kwargs) -> str:
        return to_json(event)

    @post_load()
    def _to_object(self, event_dict: Dict, **_kwargs):
        print(f'Converting to CloudEvent: {event_dict}')
        attributes = event_dict
        data = self.__get_data(event_dict)
        return CloudEvent(attributes, data)

    @staticmethod
    def __get_data(event: Dict[str, Any]) -> Optional[Any]:
        """
        Extracts cloud event data from the dictionary projection of a Cloud Event object.
        It is assumed that >only< utf-8 encoded strings are transmitted
        in EITHER base64 format OR raw bytes.

        :param event: dictionary projection of a CloudEvent object (**cloud_event)
        :returns IF data is transmitted in base64: the base64 decoded string
                 IF data is transmitted in raw bytes: the utf-8 decoded string
        """

        if not CloudEventSchema.__has_data(event):
            return None

        return CloudEventSchema.__decode_base64_data_string(event) \
            if CloudEventSchema.__has_base64_data(event) \
            else CloudEventSchema.__decode_raw_data_string(event)

    @staticmethod
    def __has_base64_data(event: Dict[str, Any]):
        return _CLOUD_EVENT_BASE64_DATA_KEY in event

    @staticmethod
    def __decode_base64_data_string(event: Dict[str, Any]) -> Optional[str]:
        """Assumes to find a base64 encoded string"""
        return base64.b64decode(event[_CLOUD_EVENT_BASE64_DATA_KEY]).decode('utf-8')

    @staticmethod
    def __has_raw_data(event: Dict[str, Any]):
        return _CLOUD_EVENT_RAW_DATA_KEY in event

    @staticmethod
    def __has_data(event: Dict[str, Any]):
        return CloudEventSchema.__has_base64_data(event) or CloudEventSchema.__has_raw_data(event)

    @staticmethod
    def __decode_raw_data_string(event) -> Optional[str]:
        """Assumes to find a string payload"""
        data = event[_CLOUD_EVENT_RAW_DATA_KEY]

        if isinstance(data, bytes):
            return data.decode(_CLOUD_EVENT_RAW_DATA_KEY)

        return data
