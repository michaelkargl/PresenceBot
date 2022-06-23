#!/bin/bash

### Usage: show_service_status --name <servie_name>
function show_service_status {
    local service_name="$2"
    echo
    echo "------------------------ $service_name ------------------------"
    echo

    systemctl status "$service_name"
}

show_service_status --name 'presence'
show_service_status --name 'presence-test'
