# Presence Bot

> This repository contains submodules!
>
> ```bash
> git clone --recurse-submodules <repo>
> ```

## Requirements

1. python3
1. docker compose

## Services

Each service produces their own README files

1. [messenger-api](./messenger-api/README.md)
1. [presence-api](./presence-api/README.md)
1. [presence-bot](./presence-bot/README.md)


## Running

The set of services is orchestrated using `docker-compose`

```sh
./start.sh
```

## Health

During execution the application writes logs into the [`logs`](./logs/README.md) folder. The logs are rotated each week.

## Setup

At the moment, the setup is documented in an external wiki
* [PresenceBot Teams Wiki](https://teams.microsoft.com/l/entity/com.microsoft.teamspace.tab.wiki/tab::de4516e0-d300-4d93-8cc2-031b726dd082?context=%7B%22subEntityId%22%3A%22%7B%5C%22pageId%5C%22%3A2%2C%5C%22origin%5C%22%3A2%7D%22%2C%22channelId%22%3A%2219%3Aa39b552c36b949e8b4a1d2b20ada2f16%40thread.tacv2%22%7D&tenantId=ccce7f5e-a35f-4bc3-8e63-b2215e7d14f9)

## Deployment

Due to the just-in-time nature of python, the app does not have to be built or prepared. Deployable versions are
tagged via git and checked out on the server `/opt/presencebot`

## Contributors

Please see [CONTRIBUTORS.md](./CONTRIBUTORS.md)
