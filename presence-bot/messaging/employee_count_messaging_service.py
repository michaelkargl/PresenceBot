from messaging.messaging_service import IMessagingService
from settings.mqtt_settings import IMqttSettings
from messaging.message_builder import IMessageBuilder
from mqtt.mqtt_publisher import IMqttPublisher

class EmployeeCountHttpMessagingService(IMessagingService[str]):
    def __init__(self, ):
        pass;

class EmployeeCountMqttMessagingService(IMessagingService[str]):
    publisher: IMqttPublisher;
    messageBuilder: IMessageBuilder;
    settings: IMqttSettings;

    def __init__(self, publisher: IMqttPublisher, messageBuilder: IMessageBuilder, settings: IMqttSettings):
        self.publisher = publisher;
        self.messageBuilder = messageBuilder;
        self.settings = settings;
    
    def sendStatus(self, value: int):
        message = self.messageBuilder.build(value);
        topic = self.settings.mqttDataTopic;

        self.publisher.publish(message, topic);