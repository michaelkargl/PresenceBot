from application import webApp
from container.containers import Container
from flask.testing import FlaskClient


class WebserverFixture:
    container: Container
    client: FlaskClient

    def __init__(self):
        webApp.testing = True
        self.client = webApp.test_client()
        self.client.container = self.container = Container()

    def __enter__(self):
        return self

    def __exit__(self, *args, **kwargs):
        self.client.__exit__(None, None, None)
