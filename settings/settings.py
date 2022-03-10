from config import Configuration, ConfigurationSet, config_from_env, config_from_json
from typing import Optional

class ISettings():
    domGeniusUser: str;
    domGeniusPassword: str;
    domGeniusLoginUrl: str;
    domGeniusAccessListUrl: str;
    accessSystemErrorRetryIntervalSeconds: float;
    accessSystemErrorMaxRetryCount: int;

class Settings(ISettings):
    _configuration: Configuration;

    def __init__(self, configuration: Configuration):
        self._configuration = configuration;
    
    @property
    def domGeniusUser(self): return self._configuration.get_str('DomGeniusUser')
    @property 
    def domGeniusPassword(self): return self._configuration.get_str('DomGeniusPassword');
    @property
    def domGeniusLoginUrl(self): return self._configuration.get_str('DomGeniusLoginUrl');
    @property
    def domGeniusAccessListUrl(self): return self._configuration.get_str('DomGeniusAccessListUrl');   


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