# TODO #27: Most settings are obsolete -> clean up
class IMessengerApiSettings:
    messenger_api_enabled: bool
    messenger_api_base_url: str
    messenger_api_method_send_message: str


# TODO #27: Most settings are obsolete -> clean up
class IPresenceApiSettings:
    presence_api_endpoint_get_employee_count: str
    presence_api_max_retry_count: int
    accessSystemErrorRetryIntervalSeconds: int


class IApiSettings:
    api_key_header: str
    api_key: str
    openapi_ui_path: str


class ApiSettings(IApiSettings):

    def __init__(self, api_key: str, api_key_header: str, openapi_ui_path: str):
        self.api_key = api_key
        self.api_key_header = api_key_header
        self.openapi_ui_path = openapi_ui_path
