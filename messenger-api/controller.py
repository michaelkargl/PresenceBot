from flask import Flask, request
import json
from werkzeug.utils import redirect
from messaging.forms_message_builder import FormsMessageBuilder
from messaging.direct_flow_messaging_service import DirectFlowMessagingService
from messaging.forms_messaging_service import FormsMessagingService
from settings.settings import import_settings


def configure_toolbar(app: Flask):
    from flask_debugtoolbar import DebugToolbarExtension 
    from uuid import uuid4
    app.config['SECRET_KEY'] = str(uuid4())
    DebugToolbarExtension(app)

def configure_swagger(app: Flask):
    from swagger_ui import api_doc;
    api_doc(app, config_path='openapi/openapi_spec.yaml', url_prefix='/swagger', editor=True)


app = Flask(__name__);
configure_toolbar(app);
configure_swagger(app);

_settings = import_settings('/run/secrets/messenger_api_secrets')

@app.route('/')
def index():
    return redirect('/swagger');

@app.route("/send/flow", methods=['POST'])
def send_flow():
    payload = request.get_data(as_text=True);
    
    messaging_service = DirectFlowMessagingService(_settings);
    messaging_service.send(payload);
    return payload;

@app.route('/send/forms', methods=['POST'])
def send_forms():
    messaging_service = FormsMessagingService(_settings, FormsMessageBuilder());
    payload = request.get_data(as_text=True);

    messaging_service.send(payload);

    return json.dumps(payload);

# curl -X POST -d bla http://localhost:5001/stdout
@app.route('/stdout', methods=['POST'])
def send_stdout():
    payload = request.get_data(as_text=True);
    print(payload);
    return json.dumps(payload);