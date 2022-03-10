from typing import Optional
from config import Configuration, ConfigurationSet, config_from_env, config_from_json


class ISettings(): pass;


# TODO: Fix property casing
class Settings(ISettings):
    _configuration: Configuration;

    def __init__(self, configuration: Configuration):
        self._configuration = configuration;
    
    @property
    def dailyLimit(self): return self._configuration.get_int('PresenceBot.DailyLimit');
    @property
    def warningThreshold(self): return self._configuration.get_float('PresenceBot.WarningThreshold');
    @property
    def dectionCycleIntervalSeconds(self): return self._configuration.get_float('PresenceBot.DectionCycleIntervalSeconds');
    @property
    def presence_api_base_url(self): return self._configuration.get_str('Api.PresenceApi.BaseUrl');
    @property
    def presence_api_endpoint_get_employee_count(self): return self._configuration.get_str('Api.PresenceApi.Actions.GetEmployeeCount');
    @property
    def presence_api_max_retry_count(self): return self._configuration.get_int('Api.PresenceApi.MaxRetryCount');
    @property
    def accessSystemErrorRetryIntervalSeconds(self): return self._configuration.get_float('Api.PresenceApi.ErrorRetryIntervalSeconds');
    
    @property
    def messenger_api_base_url(self): return self._configuration.get_str('Api.MessengerApi.BaseUrl');
    @property
    def messenger_api_method_send_message(self): return self._configuration.get_str('Api.MessengerApi.Resource.SendMessage');
    

    @property
    def mqttBroker(self): return self._configuration.get_str('Mqtt.mqttBroker');
    @property
    def mqttPort(self): return self._configuration.get_int('Mqtt.mqttPort');
    @property
    def mqttUser(self): return self._configuration.get_str('Mqtt.mqttUser');
    @property
    def mqttPassword(self): return self._configuration.get_str('Mqtt.mqttPassword');
    @property
    def mqttDataTopic(self): return self._configuration.get_str('Mqtt.mqttDataTopic');
    @property
    def connectionRetryMaxCount(self): return self._configuration.get_int('Mqtt.connectionRetryMaxCount');
    @property
    def connectionRetryIntervalSeconds(self): return self._configuration.get_float('Mqtt.connectionRetryIntervalSeconds');
    @property
    def connectionTimeoutSeconds(self): return self._configuration.get_int('Mqtt.connectionTimeoutSeconds');


def import_settings(secrets_json_path: str, env_var_prefix: Optional[str] = None, env_var_separator: Optional[str] = None):
    env_var_separator = '_' if not env_var_separator else env_var_separator
    env_var_prefix = 'CONF' if not env_var_prefix else env_var_prefix

    """Creates a hierarchical configuration set with fallback alternatives
       If a key can't be found, the lower levels are searched
       environment_variables => secrets_file => configuration_file
       
       Parameters
       ----------
        secrets_json_path : str
            points to a json file on the file system containing secret informations
            /run/secrets/my_application_secrets
        env_var_prefix : str, optional
            Defaults to "CONF"
            Environment variables prefixed with this string are processed as configuration values
            
            CONF_INTERVAL=3
            CONF_PATH=/root
        env_var_separator : str, optional
            Defaults to "_"
            Environment variables are used as configuration source (much like a json document).
            The separator splits the variable name and produces a configuration value.
            For instance, both of these represent the same value:
            
            CONF_CATEGORY_SUBCATEGORY_KEY="value"
            { "CATEGORY": { "SUBCATEGORY": { "KEY": "value" } } }
    """
    return Settings(ConfigurationSet(
        config_from_env(prefix=env_var_prefix, separator=env_var_separator),
        config_from_json(secrets_json_path, read_from_file=True),
    ));