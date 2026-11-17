# Hourly weekly-usage check for the "CatCafe Usage Check" scheduled task.
# The local /usage command reports 0 tokens, so it runs first. A one-word haiku
# call is the fallback for when its text can't be parsed.

$claude = 'C:\Users\Derek\AppData\Local\Microsoft\WinGet\Packages\Anthropic.ClaudeCode_Microsoft.Winget.Source_8wekyb3d8bbwe\claude.exe'
$jsonPath = Join-Path $PSScriptRoot 'usage.json'
$logPath = Join-Path $PSScriptRoot 'usage-log.csv'

$env:CLAUDECODE = $null

# '""' keeps the empty --tools value; Windows PowerShell 5.1 drops a plain "".
$commonArgs = @(
    '--model', 'haiku',
    '--system-prompt', 'Reply with OK.',
    '--tools', '""',
    '--strict-mcp-config',
    '--no-session-persistence',
    '--output-format', 'stream-json',
    '--verbose'
)

function Invoke-Claude([string]$Prompt) {
    $events = @()
    foreach ($line in (& $claude -p $Prompt @commonArgs 2>$null)) {
        try { $events += ConvertFrom-Json -InputObject $line -ErrorAction Stop } catch { }
    }
    return $events
}

$percent = $null
$utilization = $null
$resetsAt = $null
$status = 'no_event'
$source = 'none'

$usageResult = Invoke-Claude '/usage' | Where-Object { $_.type -eq 'result' } | Select-Object -Last 1
if ([string]$usageResult.result -match 'Current week \(all models\):\s*(\d+)%\s+used(?:.*?resets\s+([^\r\n]+))?') {
    $percent = [int]$Matches[1]
    $utilization = $percent / 100
    $resetsAt = $Matches[2]
    $status = 'not_reported'
    $source = 'usage_command'
} else {
    $rateEvent = Invoke-Claude 'Reply with OK.' | Where-Object { $_.type -eq 'rate_limit_event' } | Select-Object -Last 1
    $info = $rateEvent.rate_limit_info
    if ($info) {
        $status = $info.status
        $source = 'rate_limit_event'
        $weekly = $info.unifiedWindows.seven_day
        if ($weekly) {
            $utilization = $weekly.utilization
            $resetsEpoch = $weekly.resetsAt
        } elseif ($info.rateLimitType -eq 'seven_day') {
            $utilization = $info.utilization
            $resetsEpoch = $info.resetsAt
        }
        if ($null -ne $utilization) { $percent = [int][Math]::Round($utilization * 100) }
        if ($resetsEpoch) {
            $resetsAt = [DateTimeOffset]::FromUnixTimeSeconds([int64]$resetsEpoch).UtcDateTime.ToString('yyyy-MM-ddTHH:mm:ssZ')
        }
    }
}

$checkedUtc = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
$ok = $null -ne $percent

$record = [ordered]@{
    ok = $ok
    weekly_utilization = $utilization
    weekly_percent = $percent
    weekly_resets_at = $resetsAt
    status = $status
    source = $source
    checked_utc = $checkedUtc
}
$json = $record | ConvertTo-Json
[System.IO.File]::WriteAllText($jsonPath, $json, (New-Object System.Text.UTF8Encoding($false)))
Add-Content -Path $logPath -Value "$checkedUtc,$percent,$status" -Encoding ASCII
