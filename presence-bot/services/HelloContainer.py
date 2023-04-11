from mediatr import Mediator
from use_cases.hello_query import HelloQuery


class HelloContainer:
    def __init__(self, mediator: Mediator):
        self._mediator = mediator

    def do_work(self):
        return self._mediator.send(HelloQuery('brudi'))
