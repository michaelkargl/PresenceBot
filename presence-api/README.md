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

The presence-bot service is highly dependant on the availability of other services
- Presence API
- Messenger API

and is therefore not executable as a standalone server. To see the the presence-bot service in action, you will have to use the root-level script


```sh
cd .. && ./start.sh
```

## Tests

```sh
./run_tests.sh
```

## Health

The application exposes a `/health` endpoint to check the services availability.

```sh
tail -n100 log_week??.log
```