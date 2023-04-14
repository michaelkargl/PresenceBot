from marshmallow import Schema, fields, post_load

from messaging.dtos.presence_message_v1 import PresenceMessageV1


class PresenceMessageV1Schema(Schema):
    date = fields.Date()
    count = fields.Integer()

    @post_load
    def _to_object(self, data, **kwargs):
        return PresenceMessageV1(**data)
