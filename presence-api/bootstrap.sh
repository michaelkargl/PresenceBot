#!/bin/bash
    
pip3 install -r requirements.txt

# flask depends on this env variable to find the main file
export FLASK_DEBUG=1
export FLASK_APP='employees_controller.py'
flask run --host=0.0.0.0 --port 5000
