import unittest
from paho.mqtt.client import Client
from mqtt.mqtt_publisher import IMqttPublisher, MqttPublisher
from settings.mqtt_settings import IMqttSettings
from settings.settings import import_settings

class MqttPublisherTest(unittest.TestCase):
    _settings_path = './tests/config/settings.integration.json';
    
    # Mind that this is an integration test and therefore requires an
    # active MQTT server
    def test_sendMessage_succeedsIfPropertlyConnected(self):
        settings: IMqttSettings = import_settings(self._settings_path);
        mqttClient = Client('test-mqtt-client', clean_session=True);
        publisher: IMqttPublisher = MqttPublisher(mqttClient, settings);
        
        publisher.connect();
        for i in range(0, 10):
            publisher.publish(f'test_message {i}', 'test_topic');
        publisher.disconnect();

if __name__ == '__main__':
    unittest.main();