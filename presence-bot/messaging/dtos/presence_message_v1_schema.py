from marshmallow import Schema, fields, post_load, EXCLUDE, validate
from messaging.dtos.presence_message_v1 import PresenceMessageV1


# TODO #presence-bot#28 use and test
class PresenceMessageV1Schema(Schema):
    time = fields.DateTime(required=True)
    presence_count = fields.Integer(required=True)

    class Meta:
        # Ignores unknown fields
        unknown = EXCLUDE

    @post_load
    def _to_object(self, data, **kwargs):
        return PresenceMessageV1(**data)
