from http import HTTPStatus
from dependency_injector.wiring import Provide
from flask.views import MethodView
from flask_smorest import Blueprint
from mediatr import Mediator

from container.containers import Container
from messaging.dtos.presence_message_v1 import PresenceMessageV1
from messaging.dtos.presence_message_v1_schema import PresenceMessageV1Schema
from presentation.auth.ApiKeyAuthentication import require_api_key
from use_cases.presence_cycle_command import PresenceCycleCommand

blueprint = Blueprint('presence', __name__, url_prefix='/presence')

@blueprint.route('/')
class PresenceController(MethodView):

    def __init__(self, mediator: Mediator = Provide[Container.Mediator]):
        self._mediator = mediator

    @blueprint.response(HTTPStatus.NO_CONTENT)
    @blueprint.arguments(PresenceMessageV1Schema)
    @require_api_key
    def post(self, message: PresenceMessageV1):
        command = PresenceCycleCommand(message.date, message.count)
        self._mediator.send(command)
        return "", HTTPStatus.NO_CONTENT
