from functools import wraps
from http import HTTPStatus

from flask import Flask, request, jsonify
from mediatr import Mediator

from use_cases.hello_query import HelloQuery
from use_cases.hello_query_handler import HelloQueryHandler

app = Flask(__name__)
mediator = Mediator()

# TODO #14: setup proper inversion of control
mediator.register_handler(HelloQueryHandler)


# TODO #15: Implement proper API-Key authentication
def require_api_key(view_function):
    @wraps(view_function)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or api_key != 'SECRET!':
            return jsonify({'error': 'API key is invalid'}), HTTPStatus.FORBIDDEN
        return view_function(*args, **kwargs)
    return decorated_function


@app.route('/hello', methods=['GET'])
@require_api_key
def hello():
    command = HelloQuery("there!")
    return mediator.send(command)
