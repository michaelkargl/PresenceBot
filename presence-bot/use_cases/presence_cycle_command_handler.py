from dependency_injector.wiring import Provide
from mediatr import Mediator
from container.containers import Container
from presence_bot_service import IPresenceBotService
from use_cases.presence_cycle_command import PresenceCycleCommand


@Mediator.handler
class PresenceCycleCommandHandler:
    _presence_bot_service: IPresenceBotService

    def __init__(
            self,
            presence_bot_service: IPresenceBotService = Provide[Container.PresenceBotService],
    ):
        self._presence_bot_service = presence_bot_service
    
    def handle(self, command: PresenceCycleCommand):
        self._presence_bot_service.trigger_presence_bot(
            command.counting_date,
            command.employee_count
        )
