from http import HTTPStatus

from dependency_injector.wiring import Provide, inject
from flask.views import MethodView
from flask_smorest import Blueprint

from presentation.auth.ApiKeyAuthentication import require_api_key
from settings.presence_message_v1_subscription_settings import IPresenceMessageV1SubscriptionSettings, \
    PresenceMessageV1SubscriptionSettings

blueprint = Blueprint(
    'dapr_controller',
    __name__,
    url_prefix='/dapr')


@blueprint.route('/subscribe', methods=['GET'])
class DaprSubscribeEndpoints(MethodView):

    @require_api_key
    @blueprint.response(HTTPStatus.OK)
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

        print(f"Dapr pub/sub is subscribed to: {subscriptions}")
        return subscriptions, HTTPStatus.OK
