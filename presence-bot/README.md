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

### Enabling / Disabling

Some parts of the system can be enabled/disabled by setting the
appropriate `Enabling` configuration value. By disabling a service
it is replaced with a fake that does not depend on external
dependencies.

## Startup

```sh
# run containerized
./run-container.sh
```

## API

This application exposes functionality via endpoints.
Check out the docs for details
* [API Documentation](./docs/API.md)


## Tests

```sh
./run_tests.sh
```

This also generates a code coverage report that can be found in the project root:
* _[/htmlcov/index.html](./htmlcov/index.html)_

### Manual Tests

Since having to point and click via the browser can be quite tedious sometimes, there 
is a chance to find helpful functionality in the scripts folder. To keep things
multiplatform, the shell of choice is powershell

* _[/scripts](./scripts)_

## Health

~~The presence-bot is a background-service which does not expose any endpoints. Here, all we can really do at the moment is to analyze the logs produced during execution.~~
TBD

```sh
tail -n100 ../log_week_??.log
```