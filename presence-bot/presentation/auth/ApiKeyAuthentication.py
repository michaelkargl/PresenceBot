from copy import deepcopy
from functools import wraps
from http import HTTPStatus
from typing import Callable

from dependency_injector.wiring import Provide, inject
from flask import request, jsonify
from container.containers import Container
from settings.settings import ISettings


@inject
def _validate_api_key(api_key: str, settings: ISettings = Provide[Container.Settings]) -> bool:
    return api_key and api_key == settings.clientSecret


# Authentication is not supported by flask-smorest by default
# https://github.com/marshmallow-code/flask-smorest/issues/36
# which means that we have to add this capability ourselves.
# This decorator extends existing openapi doc with a security scheme
# section configured via api scoped API_SPEC_OPTIONS
# @see OpenAPI security schemes: https://swagger.io/docs/specification/authentication/
def _openapi_apikey_decorator(decorator: Callable, decoratee: Callable):
    decorator._apidoc = deepcopy(getattr(decoratee, "_apidoc", {}))
    decorator._apidoc.setdefault('manual_doc', {})
    decorator._apidoc['manual_doc']['security'] = [{"ApiKeyAuth": []}]
    return decorator


def require_api_key(decoratee: Callable):
    @wraps(decoratee)
    def http_apikey_decorator(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not _validate_api_key(api_key):
            return jsonify({'error': 'API key is invalid'}), HTTPStatus.FORBIDDEN
        return decoratee(*args, **kwargs)

    return _openapi_apikey_decorator(http_apikey_decorator, decoratee)
