from typing import Optional
from config import Configuration, ConfigurationSet, config_from_env, config_from_json
from settings.presence_bot_settings import IPresenceBotSettings
from settings.api_settings import IMessengerApiSettings, IApiSettings, ApiSettings
from settings.presence_message_v1_subscription_settings import IPresenceMessageV1SubscriptionSettings, \
    PresenceMessageV1SubscriptionSettings


class ISettings(
    IPresenceBotSettings,
    IMessengerApiSettings,
    IPresenceMessageV1SubscriptionSettings,
    IApiSettings
):
    @property
    def presence_message_v1_subscription(self) -> IPresenceMessageV1SubscriptionSettings:
        pass

    @property
    def api_settings(self) -> IApiSettings:
        pass


# TODO #27: Modularize settings analogue to presence_message_v1_subscription
# TODO #27: Fix property casings and spellings
# TODO #27: Clean out unused settings
class Settings(ISettings):
    _configuration: Configuration

    def __init__(self, configuration: Configuration):
        self._configuration = configuration

    @property
    def clientSecret(self) -> str:
        return self._configuration.get_str("ClientSecret")

    @property
    def dailyLimit(self) -> int:
        return self._configuration.get_int('PresenceBot.DailyLimit')

    @property
    def warningThreshold(self) -> float:
        return self._configuration.get_float('PresenceBot.WarningThreshold')

    @property
    def detectionCycleIntervalSeconds(self) -> float:
        return self._configuration.get_float('PresenceBot.DetectionCycleIntervalSeconds')

    @property
    def presence_api_base_url(self) -> str:
        return self._configuration.get_str('Api.PresenceApi.BaseUrl')

    @property
    def presence_api_endpoint_get_employee_count(self) -> str:
        return self._configuration.get_str('Api.PresenceApi.Actions.GetEmployeeCount')

    @property
    def presence_api_max_retry_count(self) -> int:
        return self._configuration.get_int('Api.PresenceApi.MaxRetryCount')

    @property
    def accessSystemErrorRetryIntervalSeconds(self) -> float:
        return self._configuration.get_float('Api.PresenceApi.ErrorRetryIntervalSeconds')

    @property
    def messenger_api_enabled(self) -> bool:
        return self._configuration.get_bool('Api.MessengerApi.Enabled')

    @property
    def messenger_api_base_url(self) -> str:
        return self._configuration.get_str('Api.MessengerApi.BaseUrl')

    @property
    def messenger_api_method_send_message(self) -> str:
        return self._configuration.get_str('Api.MessengerApi.Resource.SendMessage')

    @property
    def presence_message_v1_subscription(self) -> IPresenceMessageV1SubscriptionSettings:
        section = self._configuration.get_dict('PresenceMessageV1Subscription')
        return PresenceMessageV1SubscriptionSettings(**section)

    # TODO #27: refactor app to inject IApiSettings instead of the properties above
    @property
    def api_settings(self) -> IApiSettings:
        section = self._configuration.get_dict(ApiSettings.__name__)
        return ApiSettings(**section)


def import_settings(secrets_json_path: str, env_var_prefix: Optional[str] = None,
                    env_var_separator: Optional[str] = None) -> ISettings:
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
    ))
