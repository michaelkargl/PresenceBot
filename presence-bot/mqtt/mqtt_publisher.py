from abc import abstractmethod
from paho.mqtt import client as mqtt_client
from settings.mqtt_settings import IMqttSettings
from exceptions.not_connected_error import NotConnectedError
from exceptions.message_publishing_failed_exception import MessagePublishingFailedException
from mqtt.base_mqtt_messaging_service import MqttMessagingBase, IMqttMessagingBase

class IMqttPublisher(IMqttMessagingBase):
    @abstractmethod
    def publish(self, message: str, topic: str):
        raise NotImplementedError        

# Resources: https://docs.emqx.io/en/broker/v4.2/development/python.html#paho-python-usage-example
#            http://www.steves-internet-guide.com/loop-python-mqtt-client/
#            http://www.steves-internet-guide.com/mqtt-works/
#            http://www.steves-internet-guide.com/client-connections-python-mqtt/
class MqttPublisher(MqttMessagingBase, IMqttPublisher):

    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        super(MqttPublisher, self).__init__(client, settings);

    def publish(self, message: str, topic: str):
        (statusCode, messageId) = self.mqttClient.publish(topic, message, qos=2);
        self._ensureConnected(statusCode);
        self._ensurePublishSucceeded(statusCode);
        print(f"Sent message with id `{messageId}` to topic `{topic}`: {message}");

    def _ensureConnected(self, statusCode: int):
        connectionFailed = statusCode == mqtt_client.MQTT_ERR_NO_CONN;
        if connectionFailed:
            raise NotConnectedError(
                "Connection to mqtt broker failed with status code "+
                f"{statusCode}: {mqtt_client.error_string(statusCode)}"
            );

    def _ensurePublishSucceeded(self, statusCode: int):
        publishSucceeded = statusCode == mqtt_client.MQTT_ERR_SUCCESS;
        if not publishSucceeded:
            raise MessagePublishingFailedException(
                "Message publishing failed with status code "+
                f"{statusCode}: {mqtt_client.error_string(statusCode)}"
            );