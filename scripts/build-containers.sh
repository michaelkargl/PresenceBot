#!/bin/bash

# is_rate_limit_reached --status 17
function is_rate_limit_reached {
    local status_code=$2
    if [ "$status_code" -eq 17 ]; then
        return 0
    else
        return 1
    fi
}

function build_containers {
    docker-compose compose build
}


# on company networks the daily free docker pull limit is reached fast
# this script will periodically retry until it finds a free spot

intervalInSeconds=60
build_containers
while is_rate_limit_reached --status-code $?; do
    echo " $(date) Retrying in $intervalInSeconds..."
    sleep $intervalInSeconds
    build_containers
done