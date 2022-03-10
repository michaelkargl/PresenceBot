class IMqttSettings:
    mqttBroker: str;
    mqttPort: int;
    mqttUser: str;
    mqttPassword: str;
    mqttDataTopic: str;
    connectionRetryMaxCount: int;
    connectionRetryIntervalSeconds: float;
    connectionTimeoutSeconds: int;

