<#
.SYNOPSIS
    Triggers a presence bot presence event

.DESCRIPTION
    This function issues ficticious presence bot presence events by calling its API directly.

.PARAMETER Count
    The amount of messages to be sent (defaults to 1)

.PARAMETER Interval
    The interval at which the messages shall be issued

.PARAMETER Uri
    The full URI pointing at the presence-bot presence endpoint. See examples.

.PARAMETER ApiKey
    The presence bot api key to be able to issue web requests

.EXAMPLE
    ./Send-PresenceTestData.ps1 -Uri 'http://localhost:5002/presence' -Debug

    Sends a single presence message to the local /presence endpoint

.EXAMPLE
    ./Send-PresenceTestData.ps1 -Uri 'http://localhost:5002/presence' -Count 3 -Interval ([TimeSpan]::FromSeconds(1)) -Debug

    Sends 3 presence messages over the duration of 3 seconds
#>

Param(
# --------------------------------------------------------
    [Parameter()]
    [int] $Count = 1,
# --------------------------------------------------------
    [Parameter()]
    [TimeSpan] $Interval = [TimeSpan]::Zero,
# --------------------------------------------------------
    [Parameter()]
    [string] $ApiKey = 'bf936821-e9a5-4b88-a581-00d5bd08c025',
# --------------------------------------------------------
    [Parameter()]
    [uri] $Uri = 'http://localhost:5000/presence/'
)

Set-Variable -Scope 'Script' -Option Constant -Name 'ApiKeyHeader' -Value 'dapr-api-token'
Set-Variable -Scope 'Script' -Option Constant -Name 'DummyPubSubName' -Value 'dummy-pubsub'
Set-Variable -Scope 'Script' -Option Constant -Name 'DummyTopic' -Value 'dummy-topic'

<#
.SYNOPSIS
    Creates a new CloudEvent object.

.DESCRIPTION
    CloudEvents is a specification for describing event data in a common and vendor-neutral way,
    enabling interoperability and portability of events across different systems and services.
    The `New-CloudEvent` function allows you to create a standardized CloudEvent object by specifying
    the required metadata and data payload.

    https://github.com/cloudevents/spec

.PARAMETER PubSubName
    The name of the Pub/Sub system from which the event originates.

.PARAMETER Topic
    The topic or subject of the event, which helps categorize and identify the event.

.PARAMETER Data
    The data payload of the event. It can be an object in various formats, such as JSON, XML, or binary data.

.EXAMPLE
    New-CloudEvent -PubSubName "pubsub-mqtt" -Topic "presence_bot/presence" -Data @{ "presence": 124 }

    Creates a new CloudEvent object with the specified Pub/Sub name, topic, and data payload.
#>
Function New-CloudEvent
{
    [CmdletBinding()]
    Param(
        [Parameter(Mandatory)]
        [string] $PubSubName,
    # ------------------------
        [Parameter(Mandatory)]
        [string] $Topic,
    # ------------------------
        [Parameter(Mandatory)]
        [object] $Data
    )

    # This spec version defines the structure of the cloud event
    Set-Variable -Option Constant -Name 'CloudEventSpecVersion' -Value '1.0'


    return @{
        pubsubname = $PubSubName
        topic = $Topic
        data = $Data

        id = [guid]::NewGuid()
        time = [datetime]::UtcNow.ToString('o')
        source = $MyInvocation.MyCommand.Name
        specversion = $CloudEventSpecVersion
        type = "com.dapr.event.sent"
        datacontenttype = 'application/json'
        traceid = "00-9ab5671ef125c98127e838ba2261cc19-d1f9fb96af2f4698-01"
        traceparent = "00-9ab5671ef125c98127e838ba2261cc19-d1f9fb96af2f4698-01"
        tracestate = ''

    }
}

Function Send-PresenceTestData
{
    [CmdletBinding()]
    Param(
        [Parameter(Mandatory)]
        [uri] $Uri,
    #---------------------
        [Parameter(Mandatory)]
        [string] $ApiKey,
    #---------------------
        [Parameter(Mandatory, ValueFromPipeline)]
        [object] $Content
    )

    Write-Debug "Sending message to $Uri`: $Message"
    $Content | Invoke-WebRequest -Uri $Uri -Method Post -Headers @{
        $ApiKeyHeader = $ApiKey
    } -ContentType 'application/json'
}


1..$Count | ForEach-Object {
    $PresenceCount = [Datetime]::UtcNow.Second
    $Message = New-CloudEvent -Data $PresenceCount `
                              -PubSubName $DummyPubSubName `
                              -Topic $DummyTopic `
                              | ConvertTo-Json -Compress
    $Message | Send-PresenceTestData -Uri $Uri -ApiKey $ApiKey
    Start-Sleep -Duration $Interval
}
