from mqtt.mqtt_publisher import MqttPublisher;
from paho.mqtt import client as mqtt_client
from settings.mqtt_settings import IMqttSettings

class MqttPublisherRetryDecorator(MqttPublisher):
    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        super().__init__(client, settings);

    def connectRetryable(maxRetries: int, retryIntervalSeconds: float, currentRetries = 0):   
        try:
            print(f"Retry {currentRetries}/{maxRetries}: Connecting to broker");
            super().connect();
        except ConnectionTimeoutException as ex:
            if (not self.mqttClient.is_connected()) and currentRetries < maxRetries:
                time.sleep(retryIntervalSeconds);
                connectPublisher(maxRetries, retryIntervalSeconds, currentRetries + 1);
            else:
                raise ex;
    
    def connect(self): self.connectRetryable(
        self.settings.connectionRetryMaxCount,
        self.settings.connectionRetryIntervalSeconds
    );