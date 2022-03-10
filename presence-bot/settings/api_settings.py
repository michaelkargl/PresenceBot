class IMessengerApiSettings():
    messenger_api_base_url: str;
    messenger_api_method_send_message: str;

class IPresenceApiSettings():
    presence_api_base_url: str;
    presence_api_endpoint_get_employee_count: str;
    presence_api_max_retry_count: int;
    accessSystemErrorRetryIntervalSeconds: int;

class IApiSettings(IPresenceApiSettings, IMessengerApiSettings):
    pass;