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
    [uri] $Uri = 'http://localhost:5000/presence/',
# --------------------------------------------------------
    [Parameter()]
    [uri] $PubSubName = 'pubsub-mqtt',
# --------------------------------------------------------
    [Parameter()]
    [uri] $Topic = 'presence_bot/presence'
)


Set-Variable -Scope 'Script' -Option Constant -Name 'ApiKeyHeader' -Value 'dapr-api-token'


Function New-CloudEvent
{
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

    return @{
        pubsubname = $PubSubName
        topic = $Topic
        data = $Data

        id = [guid]::NewGuid()
        time = [datetime]::UtcNow.ToString('o')
        source = $MyInvocation.MyCommand.Name
        specversion = '1.0'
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

    
    $Content | Invoke-WebRequest -Uri $Uri -Method Post -Headers @{
        $ApiKeyHeader = $ApiKey
    } -ContentType 'application/json'
}


1..$Count | ForEach-Object {
    $PresenceCount = Get-Random -Minimum 0 -Maximum 10
    $Message = New-CloudEvent -Data $PresenceCount `
                              -PubSubName $PubSubName `
                              -Topic $Topic `
                              | ConvertTo-Json -Compress
    Write-Debug "Sending message: $Message"
    $Message | Send-PresenceTestData -Uri $Uri -ApiKey $ApiKey
    Start-Sleep -Duration $Interval
}
