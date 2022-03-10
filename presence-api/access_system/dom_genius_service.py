
import requests
from lxml import html
from datetime import date, datetime
from typing import List, Dict, Union
from requests.models import Response
from access_system.central_access_system import ICentralAccessSystem
from settings.settings import ISettings, import_settings
from exceptions.connection_timeout_error import ConnectionTimeoutException

class DomGeniusService(ICentralAccessSystem):
    def __init__(self, settings: ISettings):
        self.settings = settings;

    def login(self, username, password):
        print(f"Logging into access system with user {username}");
        session = requests.Session()
        login_data = {
            "__EVENTTARGET": "",
            "Login_ASPxCallbackPanel_Datenbank_ASPxComboBox1_VI": "GENIUS_Online_MSSQL_2008",
            "Login_ASPxCallbackPanel$Datenbank_ASPxComboBox1": "GENIUS_Online_MSSQL_2008",
            "Login_ASPxCallbackPanel_Datenbank_ASPxComboBox1_DDDWS": "0:0:-1:-10000:-10000:0:-10000:-10000:1:0:0:0",
            "Login_ASPxCallbackPanel$Datenbank_ASPxComboBox1$DDD$L": "GENIUS_Online_MSSQL_2008",
            "Login_ASPxCallbackPanel_Sprache_ASPxComboBox_VI": "en-dom",
            "Login_ASPxCallbackPanel$Sprache_ASPxComboBox": "English",
            "Login_ASPxCallbackPanel$Benutzer_ASPxTextBox1": username,
            "Login_ASPxCallbackPanel$Passwort_ASPxTextBox1": password,
            "__CALLBACKID": "KennwortUeberpruefen_ASPxCallbackPanel",
            "__CALLBACKPARAM": "c0:Kennwort",
        }
        session.get(self.settings.domGeniusLoginUrl)
        session.post(self.settings.domGeniusLoginUrl, login_data)
        return session;

    def _isSessionTimeoutReached(self, response: Response):
        return "Kennwortneueingabe" in response.text;

    def _getRawAccessList(self):
        url = self.settings.domGeniusAccessListUrl;
        session = self.login(self.settings.domGeniusUser, self.settings.domGeniusPassword)

        try:
            response = session.get(url)

            if self._isSessionTimeoutReached(response):
                raise ConnectionTimeoutException(description='Session timeout during request "{}".'.format(url));
            
            rawResponse = html.fromstring(response.text)
        finally:
            session.close()
        
        return rawResponse;

    def getEmployeesPresent(self, date: date) -> list:
        currently_in_the_office = [];

        access_list = self.getLiveAccessList();
        for person in access_list:
            if ("Freigabe / Zutritt" not in person["state"]) or ("Portier" in person["name"]):
                continue
            if person["date"].date() == date and person["name"] not in currently_in_the_office:
                currently_in_the_office.append(person["name"])

        return currently_in_the_office;

    def getEmployeeCount(self, date: date) -> int:
        currently_in_the_office =  self.getEmployeesPresent(date);
        return len(currently_in_the_office);

    def getLiveAccessList(self) -> List[Dict[str, Union[datetime, str]]]:
        tree = self._getRawAccessList();

        people = tree.xpath(
            '//table[@id="ctl00_MainContent_cbpOnlineEventRefresh_OnlineEreignisGrid_DXMainTable"]/tr[@class="dxgvDataRow_MetropolisDOM"]/td[@class="dxgv"][5]/text()')
        state = tree.xpath(
            '//table[@id="ctl00_MainContent_cbpOnlineEventRefresh_OnlineEreignisGrid_DXMainTable"]/tr[@class="dxgvDataRow_MetropolisDOM"]/td[@class="dxgv"][3]/text()')
        dates = tree.xpath(
            '//table[@id="ctl00_MainContent_cbpOnlineEventRefresh_OnlineEreignisGrid_DXMainTable"]/tr[@class="dxgvDataRow_MetropolisDOM"]/td[@class="dxgv"][1]/span/text()')

        if len(people) != len(dates) or len(state) != len(people):
            return []

        access_list = []
        for i in range(len(people)):
            name = str(people[i]).strip()
            date = str(dates[i])
            if len(name) == 0 or len(date) == 0:
                continue
            date = datetime.strptime(date[4:], '%d.%m.%Y %H:%M:%S')
            access_list.append({"date": date, "name": name, "state": state[i]})

        return access_list;

if __name__ == '__main__':
    settings = import_settings('/test_secrets');
    accessList = DomGeniusService(settings).getLiveAccessList();
    print(accessList);