#!/bin/bash

if which docker-compose; then
    docker-compose up --build --force-recreate
    exit $?
fi


label='presence-api'
version='latest'
tag="$label:$version"

docker image rm "$tag"
docker build --tag "$tag" .

secret_name='presence_api_secrets'

# https://docs.docker.com/engine/swarm/secrets/
# https://docs.docker.com/engine/reference/commandline/secret_create/#create-a-secret-with-a-file
docker secret create "$secret_name" '.secrets/presence_api_secrets.json'


service_name='presence-api-service'
docker service rm "$service_name"
docker service create --name "$service_name" \
                      --publish 5000:5000 \
                      --replicas=1 \
                      --secret "$secret_name" \
                      "$tag"