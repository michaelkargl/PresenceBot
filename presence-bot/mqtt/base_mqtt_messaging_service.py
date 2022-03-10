from exceptions.connection_timeout_error import ConnectionTimeoutException
from settings.mqtt_settings import IMqttSettings
from paho.mqtt import client as mqtt_client
import time


class BaseMqttMessagingService():
    def __init__(self, client: mqtt_client.Client, settings: IMqttSettings):
        self.mqttClient = client;
        self.settings = settings;
    
    def on_connect(self, client, data, flags, rc):
            # 0: Connection successful
            # 1: Connection refused – incorrect protocol version
            # 2: Connection refused – invalid client identifier
            # 3: Connection refused – server unavailable
            # 4: Connection refused – bad username or password
            # 5: Connection refused – not authorised
            # 6-255: Currently unused.
            if self.mqttClient.is_connected():
                print("Connected to MQTT Broker!")
            else:
                print("Failed to connect, return code %d\n", rc);

    def __on_disconnect(self, client, userdata, rc):
        print(f"Disconnecting reason {rc}");

    def __waitForConnection(self, seconds=1):
        for second in range(seconds):
            if self.mqttClient.is_connected():
                return True;
            
            print(f"{second}/{seconds}: Waiting until connected...");
            time.sleep(1);
        
        print("Timeout reached...");
        return False;

    def connect(self):
        if self.mqttClient.is_connected():
            print("Mqtt Client already connected.");
            return; # already in desired state

        self.mqttClient.username_pw_set(
            self.settings.mqttUser, 
            self.settings.mqttPassword
        );

        self.mqttClient.on_connect = self.on_connect;
        self.mqttClient.on_disconnect = self.__on_disconnect;
        
        self.mqttClient.connect(
            self.settings.mqttBroker,
            self.settings.mqttPort
        );
        self.mqttClient.loop_start();
        
        if not self.__waitForConnection(seconds=self.settings.connectionTimeoutSeconds):
            raise ConnectionTimeoutException();

    def disconnect(self):
        if self.mqttClient.is_connected():
            self.mqttClient.loop(); # Finish rw buffer iteration
            self.mqttClient.disconnect();
