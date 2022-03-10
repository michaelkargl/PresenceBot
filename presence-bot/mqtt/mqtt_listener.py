import time
import logging;
from mqtt.base_mqtt_messaging_service import BaseMqttMessagingService
from settings.mqtt_settings import IMqttSettings
from paho.mqtt import client as mqtt_client
from abc import abstractmethod
from typing import List


class IMqttListener:
    @abstractmethod
    def listen(self, topic: str): raise NotImplementedError;
    @abstractmethod
    def unlisten(self, topic: str): raise NotImplementedError;

class MqttListener(BaseMqttMessagingService, IMqttListener):
    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        super().__init__(client, settings);
        self.logger = logging.getLogger(__name__);
        self.logger.setLevel(logging.DEBUG);

    def on_connect(self, client, data, flags, rc):
        super().on_connect(client, data, flags, rc);

    def listen(self, topic: str, on_message):
        self.logger.info(f"Subscribing to topic {topic}");
        self.connect();
        self.mqttClient.subscribe(topic);
        self.mqttClient.message_callback_add(topic, on_message);

    def unlisten(self, topic: str):
        if not self.mqttClient.is_connected():
            return;
        self.mqttClient.message_callback_remove(topic);
        self.mqttClient.unsubscribe(topic);

def main(argv: List[str]):
    client = mqtt_client.Client(client_id="mqtt_listener__2d9fbabc-91d4-4557-b5e4-362df3c0516b");
    settings: IMqttSettings = MqttSettings();
    listener: IMqttListener = MqttListener(client, settings);

    def _on_message_print(client, userdata, message):
        print(f"Received: {message.topic}: {message.payload}")

    listener.connect();
    listener.listen(settings.mqttDataTopic, _on_message_print);

    time.sleep(4);

    listener.unlisten(settings.mqttDataTopic);

if __name__ == "__main__":
    import sys;
    main(sys.argv);
