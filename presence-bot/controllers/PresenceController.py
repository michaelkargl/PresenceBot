from dependency_injector.wiring import Provide, inject
from flask import Blueprint
from container.containers import Container
from mediatr import Mediator

from presentation.auth.ApiKeyAuthentication import require_api_key
from use_cases.hello_query import HelloQuery

presence = Blueprint('presence', __name__, url_prefix='/presence')


@presence.route('/', methods=['GET'])
@require_api_key
@inject
def index(mediator: Mediator = Provide[Container.Mediator]):
    return mediator.send(HelloQuery("presence"))
