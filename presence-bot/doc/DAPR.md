# Dapr

## API Key Authorization

API endpoints are secured with API-Keys (using the `@require_api_key`). This means that we'll have to 
tell Dapr about it so that it is able to handle its
'sidecar <-> app' communication.

Every dapr [sidecar scan for am environment variable][Dapr API Token Authentication] called `APP_API_TOKEN` which it then uses to enrich every 'sidecar -> app' request with a new `dapr-api-token: <token>` header.
Therefore, whenever this API Key is rotated, the environment variable in the
docker compose sidecar service will also have to be updated as well.


## Resources

* [Dapr API Token Authentication]

[Dapr API Token Authentication]: https://docs.dapr.io/operations/security/app-api-token/#configure-app-api-token-authentication-in-dapr
