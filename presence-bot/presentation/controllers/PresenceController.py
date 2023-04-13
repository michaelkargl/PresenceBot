from http import HTTPStatus
import orjson

from dependency_injector.wiring import Provide, inject
from flask import Blueprint, request
from mediatr import Mediator

from container.containers import Container
from messaging.presence_message_v1 import PresenceMessageV1
from presentation.auth.ApiKeyAuthentication import require_api_key
from use_cases.presence_cycle_command import PresenceCycleCommand

presence = Blueprint('presence', __name__, url_prefix='/presence')


def _map_to_presence_cycle_command(message: str) -> PresenceCycleCommand:
    presence_message_dict: dict = orjson.loads(message)
    presence_message = PresenceMessageV1(**presence_message_dict)
    return PresenceCycleCommand(presence_message.date, presence_message.count)


# TODO #21: Introduce OpenAPI documentation
@presence.route('/', methods=['POST'])
@require_api_key
@inject
def index(mediator: Mediator = Provide[Container.Mediator]):
    message = request.get_data()
    command = _map_to_presence_cycle_command(message)
    mediator.send(command)
    return "", HTTPStatus.NO_CONTENT
