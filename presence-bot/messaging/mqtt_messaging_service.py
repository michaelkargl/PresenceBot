from messaging.messaging_service import IMessagingService
from settings.mqtt_settings import IMqttSettings
from messaging.message_builder import IMessageBuilder
from mqtt.mqtt_publisher import IMqttPublisher

class MqttMessagingService(IMessagingService[str]):
    publisher: IMqttPublisher;
    settings: IMqttSettings;

    def __init__(self, publisher: IMqttPublisher, settings: IMqttSettings):
        self.publisher = publisher;
        self.settings = settings;
    
    def sendStatus(self, message: str):
        topic = self.settings.mqttDataTopic;
        self.publisher.publish(message, topic);