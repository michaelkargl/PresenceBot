# Dapr

## API Key Authorization

Since non-public API endpoints are secured with API-Keys (using the `@require_api_key`), Dapr
needs to be configured to use that key in all of its 'sidecar <-> app' communication.

This is done using the [Dapr API Token Authentication]. The Dapr sidecar scans for
an environment variable called `APP_API_TOKEN` whose value it will use to append
every 'sidecar -> app' call with a dedicated `dapr-api-token: <token>` header.
Therefore, whenever this API Key is rotated, the environment variable in the
docker compose sidecar service must be updated as well.

## Resources

* [Dapr API Token Authentication]

[Dapr API Token Authentication]: https://docs.dapr.io/operations/security/app-api-token/#configure-app-api-token-authentication-in-dapr
