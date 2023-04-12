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
        [string] $Content
    )

    $Content | Invoke-WebRequest -Uri $Uri -Method Post -Headers @{
        'X-API-Key' = $ApiKey
    } -ContentType 'application/json'
}


1..$Count | ForEach-Object {
    $Message = @{
        date = [DateTime]::Today
        count = Get-Random -Minimum 0 -Maximum 10
    } | ConvertTo-Json -Compress

    Write-Debug "Sending message: $Message"
    $Message | Send-PresenceTestData -Uri $Uri -ApiKey $ApiKey
    Start-Sleep -Duration $Interval
}