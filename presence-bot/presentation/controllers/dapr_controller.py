from http import HTTPStatus
from logging import Logger
from typing import Final

from dependency_injector.wiring import Provide, inject
from flask.views import MethodView
from flask_smorest import Blueprint

from logger.logger_factory import ILoggerFactory
from presentation.auth.ApiKeyAuthentication import require_api_key
from settings.presence_message_v1_subscription_settings import IPresenceMessageV1SubscriptionSettings, \
    PresenceMessageV1SubscriptionSettings

BLUEPRINT: Final[Blueprint] = Blueprint(
    'dapr_controller',
    __name__,
    url_prefix='/dapr')


@BLUEPRINT.route('/subscribe', methods=['GET'])
class DaprSubscribeEndpoints(MethodView):
    __logger: Final[Logger]

    def __init__(self, logger_factory: ILoggerFactory = Provide[ILoggerFactory.__name__]):
        self.__logger = logger_factory.create(DaprSubscribeEndpoints.__name__)

    @require_api_key
    @BLUEPRINT.response(HTTPStatus.OK)
    @inject
    def get(
            self,
            subscription_settings: IPresenceMessageV1SubscriptionSettings = Provide[
                PresenceMessageV1SubscriptionSettings.__name__
            ]):
        subscriptions = []

        if subscription_settings.enabled:
            subscriptions.append({
                'pubsubname': subscription_settings.pub_sub_name,
                'topic': subscription_settings.topic,
                'route': subscription_settings.endpoint_route
            })

        self.__logger.debug("Dapr pub/sub is subscribed to: %s", subscriptions)
        return subscriptions, HTTPStatus.OK
