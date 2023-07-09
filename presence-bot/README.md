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

Some services highly depend on external infrastructure (
other services, database, message broker). In order to ease
development, fake services have been implemented that can be 
swapped in if necessary.

These services can be enabled or disabled via app settings.
Toggling `Enable` to false, either disables a portion of the code
or configures a fake to take its place.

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