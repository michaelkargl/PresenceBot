from logging import Logger;
from mqtt.base_mqtt_messaging_service import MqttMessagingBase
from settings.mqtt_settings import IMqttSettings
from paho.mqtt import client as mqtt_client
from abc import abstractmethod


class IMqttListener:
    @abstractmethod
    def listen(self, topic: str): raise NotImplementedError;
    @abstractmethod
    def unlisten(self, topic: str): raise NotImplementedError;

class MqttListener(MqttMessagingBase, IMqttListener):
    _logger: Logger;

    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings, logger: Logger):
        super().__init__(client, settings);
        self._logger = logger;

    def on_connect(self, client, data, flags, rc):
        super().on_connect(client, data, flags, rc);

    def listen(self, topic: str, on_message):
        '''
        @parameter on_message:
           called when a message has been received on a topic that the client subscribes to.
           The message variable is a MQTTMessage that describes all of the message parameters.
        @example
           listen(
            'time/seconds',
            lambda client, userdata, message: print(f"{message.topic}: {message.payload}")
           )
        '''
        self._logger.info(f"Subscribing to topic {topic}");
        self.connect();
        self.mqttClient.subscribe(topic);
        self.mqttClient.message_callback_add(topic, on_message);

    def unlisten(self, topic: str):
        self.mqttClient.message_callback_remove(topic);
        self.mqttClient.unsubscribe(topic);
        self.disconnect();
