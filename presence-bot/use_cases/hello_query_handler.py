import json
from mediatr import Mediator
from .hello_query import HelloQuery

@Mediator.handler
class HelloQueryHandler():
    def handle(self, command: HelloQuery):
        return json.dumps({
            "hello": "hello",
            "name": command.name
        });
