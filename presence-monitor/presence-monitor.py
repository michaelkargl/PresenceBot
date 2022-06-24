import logging
from time import sleep
from paho.mqtt.client import Client as MqttClient;
from settings.settings import import_settings;
from settings.mqtt_settings import IMqttSettings;
from mqtt.mqtt_listener import IMqttListener, MqttListener;
from message_processor import MessageProcessor;

logger = logging.getLogger(__name__);

def _block_thread(healthCheckIntervalSeconds: int):
    while 1:
        print(
            'Still happily blocking the thread for the mqtt listener!'+
            f'Going to bed now for another {healthCheckIntervalSeconds} seconds, good night!',
        );
        sleep(healthCheckIntervalSeconds);

messageProcessor = MessageProcessor();
mqttClient = MqttClient(client_id="presence-monitor-6071fa7f-64c2-4f50-aac9-4bebd43dee78");
settings: IMqttSettings = import_settings('./.secrets/presence-monitor_secrets.json')
listener: IMqttListener = MqttListener(
    mqttClient,
    settings,
    logging.getLogger(MqttListener.__name__)
);

try:
    print("Connecting listener");
    listener.connect();
    listener.listen(
        settings.mqttDataTopic,
        lambda client, userdata, message: messageProcessor.process(message.payload.decode('utf-8'))
        # lambda client, userdata, message: print(message.payload.decode('utf-8'))
    );

    _block_thread(healthCheckIntervalSeconds=5);
finally:
    listener.unlisten(settings.mqttDataTopic);