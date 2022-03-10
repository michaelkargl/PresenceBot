#!/bin/bash

pip3 install -r requirements.txt

export FLASK_DEBUG=$([ -n "$CONF_DEBUG_ENABLE_BIT" ] && echo "$CONF_DEBUG_ENABLE_BIT" || echo 0)
export FLASK_APP='controller.py'
flask run --host=0.0.0.0 --port 5001