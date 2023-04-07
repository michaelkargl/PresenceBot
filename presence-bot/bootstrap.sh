#!/bin/bash
    
pip3 install -r requirements.txt

#python3 access.py

# flask depends on this env variable to find the main file
export FLASK_APP="presence_bot_controller.py"
export FLASK_DEBUG=1
flask run --host=0.0.0.0 --port 5002
