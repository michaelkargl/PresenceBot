#!/bin/bash

if ! which docker-compose; then
    pip install docker-compose
fi

docker-compose up --build
