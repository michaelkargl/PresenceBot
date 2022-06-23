# Presence Bot

## Requirements

1. python3
1. docker-compose
1. Running Presence API
1. Running Messenger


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

The presence-bot is a background-service which does not expose any endpoints. Here, all we can really do at the moment is to analyze the logs produced during execution.

```sh
tail -n100 ../log_week_??.log
```