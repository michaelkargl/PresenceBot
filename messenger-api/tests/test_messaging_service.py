import unittest
from settings.settings import ISettings
from messaging.messaging_service import IMessagingService


class MessagingServiceTest(unittest.TestCase):
    settings: ISettings;
    messagingService: IMessagingService[str];
        
    @unittest.skip("Actually calls http services, enable if needed.")
    def test_sendMessage(self):
        self.given_settings();
        self.given_messaging_service();
        
        self.when_sending_message();

        self.then_no_exception_was_raised();

    def given_settings(self):
        self.settings = TestSettings();

    def given_messaging_service(self):
        self.messagingService = MessagingService(self.settings); 
    
    def when_sending_message(self):
        self.messagingService.send(123);

    def then_no_exception_was_raised(self):
        self.assertTrue(True);

if __name__ == '__main__':
    unittest.main()