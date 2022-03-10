import unittest
from unittest.mock import MagicMock, create_autospec
from paho.mqtt import client as mqtt_client
from mqtt.mqtt_publisher import MqttPublisher
from settings.mqtt_settings import IMqttSettings
from exceptions.not_connected_error import NotConnectedError;

class MqttPublisherTest(unittest.TestCase):
    publisher: MqttPublisher = None;
    settings: IMqttSettings = None;

    def test_sendMessage_raisesConnectionErrorIfNotConnected(self):
        self.given_disconnected_messaging_service();

        with self.assertRaises(NotConnectedError):
            self._when_publishingMessage();


    def _with_mqtt_client_connection(self, isConnected: bool):
        self.client.is_connected = MagicMock(return_value = isConnected);

    def given_mqtt_settings(self):
        self.settings = create_autospec(IMqttSettings);
        self.settings.mqttDataTopic = 'test_topic';
        self.settings.mqttBroker = 'test_broker';
        self.settings.mqttUser = 'test_user';
        self.settings.mqttPassword = 'test_password';
        self.settings.mqttPort = 'test_port';
        self.settings.connectionRetryIntervalSeconds = 0;
        self.settings.connectionRetryMaxCount = 0;

    def _given_mocked_mqtt_client(self):
        self.client = create_autospec(mqtt_client.Client);

    def _given_messaging_service(self):
        self.given_mqtt_settings();
        self._given_mocked_mqtt_client();
        self.publisher = MqttPublisher(self.client, self.settings);

    def given_disconnected_messaging_service(self): self.given_messaging_service_with_connection(False);
    def given_connected_messaging_service(self): self.given_messaging_service_with_connection(True);
    def given_messaging_service_with_connection(self, connectionState: bool):
        self._given_messaging_service();
        self._with_mqtt_client_connection(connectionState);

    def _when_publishingMessage(self):
        self.publisher.publish("Fake_message", "Fake_topic");


if __name__ == '__main__':
    unittest.main();