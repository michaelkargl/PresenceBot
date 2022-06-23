#!/bin/bash

if [ ! $UID ]; then
    echo "Please run with elevated privileges"
    echo "Packages need to be installed."
    exit 1
fi

function install-precompiled {
    # https://github.com/docker/compose-cli/releases
    local compose_path='/usr/local/bin/docker-compose'
    local download_url='https://github.com/docker/compose-cli/releases/download/v2.0.0-rc.2/docker-compose-linux-armv7'

    curl -L "$download_url" -o "$compose_path"
    chmod +x "$compose_path"
}


function pip-install {
    # needed to compile arm specific libraries
    apt-get install rustc

    # Build dependencies
    apt install -y python3-pip libffi-dev

    pip3 install -y docker-compose

    # clean up tools we don't need
    apt remove -y rustc
}

# pip-install
install-precompiled