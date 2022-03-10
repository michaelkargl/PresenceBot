import unittest;
from typing import Any
from mqtt.base_mqtt_messaging_service import BaseMqttMessagingService
from unittest.mock import MagicMock, create_autospec
from paho.mqtt import client as mqtt_client
from settings.mqtt_settings import IMqttSettings
from exceptions.connection_timeout_error import ConnectionTimeoutException;

class BaseMessagingServiceTest(unittest.TestCase):
    settings: IMqttSettings = None;
    client: mqtt_client.Client = None;
    baseMqttMessagingService: BaseMqttMessagingService = None;

    def test_connect_breaksIfAlreadyConnected(self):
        self._given_connected_messaging_service();
        self._when_connecting_while_ignoring_timeouts();
        
        self._then_mqttConnectCalled(times=0);

    def test_connect_credentialsSet(self):
        self._given_disconnected_messaging_service();
        self._when_connecting_while_ignoring_timeouts();

        self.then_mqttCredentialSet();

    def test_connect_connectCalled(self):
        self._given_disconnected_messaging_service();
        self._when_connecting_while_ignoring_timeouts();

        self._then_mqttConnectCalled(times = 1);

    def test_connect_raisesTimeoutExceptionIfUnsuccessful(self):
        self._given_disconnected_messaging_service();
        
        with self.assertRaises(ConnectionTimeoutException):
            self._when_connecting();

    def given_mqtt_settings(self):
        self.settings = create_autospec(IMqttSettings);
        self.settings.mqttDataTopic = 'test_topic';
        self.settings.mqttBroker = 'test_broker';
        self.settings.mqttUser = 'test_user';
        self.settings.mqttPassword = 'test_password';
        self.settings.mqttPort = 'test_port';
        self.settings.connectionRetryIntervalSeconds = 0;
        self.settings.connectionRetryMaxCount = 0;
        self.settings.connectionTimeoutSeconds = 0;

    def _given_mocked_mqtt_client(self):
        self.client = create_autospec(mqtt_client.Client);

    def _with_mqtt_client_connection(self, isConnected: bool):
        self.client.is_connected = MagicMock(return_value = isConnected);

    def _given_disconnected_messaging_service(self): self.given_messaging_service_with_connection(False);
    def _given_connected_messaging_service(self): self.given_messaging_service_with_connection(True);
    def given_messaging_service_with_connection(self, connectionState: bool):
        self._given_messaging_service();
        self._with_mqtt_client_connection(connectionState);

    def _given_messaging_service(self):
        self.given_mqtt_settings();
        self._given_mocked_mqtt_client();
        self.baseMqttMessagingService = BaseMqttMessagingService(
            self.client,
            self.settings
        );

    def _when_connecting(self):
        self.baseMqttMessagingService.connect();
    
    def _when_connecting_while_ignoring_timeouts(self):
        try:
           self._when_connecting();
        except ConnectionTimeoutException:
            pass;

    def _then_mqttConnectCalled(self, times = 1):
        self._helper_assertMockCalled(self.client.connect, times);

    def then_mqttCredentialSet(self):
        self._helper_assertMockCalled(self.client.username_pw_set, times = 1);
        self.client.username_pw_set.assert_called_with(
            self.settings.mqttUser,
            self.settings.mqttPassword
        );

    def _helper_assertMockCalled(self, mock: Any, times=1):
        if (times <= 0):
            mock.assert_not_called();
        else:
            mock.assert_called();

        actualTimes = mock.call_count
        self.assertEqual(
            actualTimes,
            times,
            f"Expected mock call count ({times}) differs from reality ({actualTimes})."
        )