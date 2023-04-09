from functools import wraps
from http import HTTPStatus

from dependency_injector.wiring import Provide, inject
from flask import request, jsonify
from container.containers import Container
from settings.settings import ISettings


@inject
def _get_configured_client_secret(settings: ISettings = Provide[Container.Settings]):
    return settings.clientSecret


def _validate_api_key(api_key: str) -> bool:
    return api_key and api_key == _get_configured_client_secret()


def require_api_key(view_function):
    @wraps(view_function)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not _validate_api_key(api_key):
            return jsonify({'error': 'API key is invalid'}), HTTPStatus.FORBIDDEN
        return view_function(*args, **kwargs)

    return decorated_function
