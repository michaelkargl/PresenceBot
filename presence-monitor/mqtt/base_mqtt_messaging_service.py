from abc import abstractmethod
from settings.mqtt_settings import IMqttSettings
from paho.mqtt import client as mqtt_client

class IMqttMessagingBase:
    @abstractmethod
    def connect(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def disconnect(self) -> None:
        raise NotImplementedError


class MqttMessagingBase(IMqttMessagingBase):
    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        self.mqttClient = client;
        self.settings = settings;

    def connect(self):
        print(f"Connecting to {self.settings.mqttBroker}:{self.settings.mqttPort}");
        self.mqttClient.username_pw_set(self.settings.mqttUser, self.settings.mqttPassword);    
        self.mqttClient.connect(self.settings.mqttBroker, self.settings.mqttPort);
        self.mqttClient.loop_start();
    

    def disconnect(self):
        self._finish_readwrite_buffer_iteration();
        self.mqttClient.disconnect();

    def _finish_readwrite_buffer_iteration(self):
        self.mqttClient.loop()