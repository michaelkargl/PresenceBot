import base64
from marshmallow import Schema, fields, post_load, EXCLUDE, validate
from typing import Any, Dict, Optional
from cloudevents.http import CloudEvent

_cloud_event_raw_data_key = 'data'
_cloud_event_base64_data_key = 'base64_data'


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

    @post_load()
    def _to_object(self, event_dict: Dict, **_kwargs):
        print(f'Converting to CloudEvent: {event_dict}')
        attributes = event_dict
        data = self.__get_data(event_dict)
        return CloudEvent(attributes, data)

    @staticmethod
    def __get_data(event: Dict[str, Any]) -> Optional[Any]:
        """This function expects to find either raw or base64 encoded json content."""
        _cloud_event_raw_data_key
        if not CloudEventSchema.__has_data(event):
            return None

        return CloudEventSchema.__get_base64_data(event) \
            if CloudEventSchema.__has_base64_data(event) \
            else CloudEventSchema.__get_raw_data(event)

    @staticmethod
    def __has_base64_data(event: Dict[str, Any]):
        return _cloud_event_base64_data_key in event

    @staticmethod
    def __get_base64_data(event: Dict[str, Any]) -> Optional[str]:
        """Assumes to find a base64 encoded string"""
        return base64.b64decode(event[_cloud_event_base64_data_key]).decode('utf-8')

    @staticmethod
    def __has_raw_data(event: Dict[str, Any]):
        return _cloud_event_raw_data_key in event

    @staticmethod
    def __has_data(event: Dict[str, Any]):
        return CloudEventSchema.__has_base64_data(event) or CloudEventSchema.__has_raw_data(event)

    @staticmethod
    def __get_raw_data(event):
        """Assumes to find a string payload"""
        data = event[_cloud_event_raw_data_key]

        if isinstance(data, bytes):
            return data.decode(_cloud_event_raw_data_key)

        return data
