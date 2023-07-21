class IPresenceMessageV1SubscriptionSettings:
    enabled: bool
    pub_sub_name: str
    topic: str
    endpoint_route: str

class PresenceMessageV1SubscriptionSettings(IPresenceMessageV1SubscriptionSettings):
    enabled: bool
    pub_sub_name: str
    topic: str
    endpoint_route: str
    
    def __init__(self,
                 enabled: bool,
                 pub_sub_name: str,
                 topic: str,
                 endpoint_route: str):
        self.enabled = enabled
        self.pub_sub_name = pub_sub_name
        self.topic = topic
        self.endpoint_route = endpoint_route
