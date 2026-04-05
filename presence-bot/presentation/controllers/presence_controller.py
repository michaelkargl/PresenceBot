import datetime
from http import HTTPStatus
from typing import Final

from cloudevents.http import CloudEvent
from dependency_injector.wiring import Provide
from flask.views import MethodView
from flask_smorest import Blueprint
from mediatr import Mediator
from messaging.dtos.cloud_event_schema import CloudEventSchema
from presentation.auth.ApiKeyAuthentication import require_api_key
from use_cases.presence_cycle_command import PresenceCycleCommand

BLUEPRINT: Final[Blueprint] = Blueprint('presence', __name__, url_prefix='/presence')
_MEDIATOR_DI_SYMBOL: Final[str] = 'Mediator'


@BLUEPRINT.route('/')
class PresenceController(MethodView):

    def __init__(self, mediator: Mediator = Provide[_MEDIATOR_DI_SYMBOL]):
        self._mediator = mediator

    @require_api_key
    @BLUEPRINT.response(HTTPStatus.NO_CONTENT)
    @BLUEPRINT.arguments(CloudEventSchema)
    def post(self, event: CloudEvent):
        # TODO presence-bot#28: refactor to PresenceMessageV1Schema
        # message = PresenceMessageV1Schema().loads(event.data)
        presence_count: int = event.data

        command = PresenceCycleCommand(datetime.datetime.utcnow(), presence_count)
        self._mediator.send(command)

        return "", HTTPStatus.NO_CONTENT
