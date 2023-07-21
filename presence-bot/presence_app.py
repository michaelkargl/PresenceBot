from typing import Final, Container

from flask import Flask


class PresenceApp(Flask):
    __container: Final[Container]

    def __init__(self, import_name: str, container: Container):
        super().__init__(import_name)
        self.__container = container
