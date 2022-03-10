import json
from time import time
from abc import abstractmethod
from paho.mqtt import client as mqtt_client
from messaging.messaging_service import IMessagingService
from settings.mqtt_settings import IMqttSettings
from messaging.message_builder import IMessageBuilder
from exceptions.not_connected_error import NotConnectedError
from mqtt.base_mqtt_messaging_service import BaseMqttMessagingService

class IMqttPublisher:
    @abstractmethod
    def publish(self, message: str, topic: str):
        raise NotImplementedError        

# Resources: https://docs.emqx.io/en/broker/v4.2/development/python.html#paho-python-usage-example
#            http://www.steves-internet-guide.com/loop-python-mqtt-client/
#            http://www.steves-internet-guide.com/mqtt-works/
#            http://www.steves-internet-guide.com/client-connections-python-mqtt/
class MqttPublisher(BaseMqttMessagingService, IMqttPublisher):

    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        super(MqttPublisher, self).__init__(client, settings);

    def publish(self, message: str, topic: str):
        if not self.mqttClient.is_connected():
            raise NotConnectedError();

        response = self.mqttClient.publish(topic, message, qos=2);
        response.wait_for_publish();

        statusCode = response[0]
        if statusCode == 0:
            print(f"Sent `{message}` to topic `{topic}`")
        else:
            print(f"Failed to send message to topic {topic}");


if __name__ == '__main__':
    client = mqtt_client.Client('mqtt_publisher__c1eb6b60-3148-4e66-8fc3-47870b71d65e');
    settings = MqttSettings();
    publisher = MqttPublisher(client, settings);

    publisher.connect();
    msgCount = 0

    try:
        while True:
            msgCount += 1;
            
            message = f"Message: {msgCount}";
            publisher.publish(message, topic = settings.mqttDataTopic);
            
            # Give the mqtt thread some time to work off its buffer
            time.sleep(1);
    finally:
        publisher.disconnect();