# Presence API

## Requirements

1. python3
1. docker-compose

## Configuration

Configuration is done in cascading  layers. If a value can't be found, the layer below is questioned.

1. Environment variables (`CONF_Value`)
1. Configuration file (.secrets)

> The `.secrets folder is explicitly gitignored to prevent accidental leakage of credentials. You can use the provided template to configure

## Startup

```sh
# run containerized
./run-container.sh
```

## Tests

```sh
./run_tests.sh
```

## Health

The application exposes a `/health` endpoint to check the services availability.

```sh
curl --request GET http://presence-bot.local:5000/presence
```