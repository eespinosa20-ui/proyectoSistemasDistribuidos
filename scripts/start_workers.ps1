param(
    [string]$Coordinator,

    [string]$DataVersion,

    [ValidateRange(1, 100)]
    [int]$Workers = 1,

    [switch]$AllClasses
)

$ErrorActionPreference = 'Stop'
$compose = Join-Path $PSScriptRoot '../compose.workers.yml'
$envFile = Join-Path $PSScriptRoot '../.env'
$composeArgs = @('-f', $compose)
if (Test-Path -LiteralPath $envFile -PathType Leaf) {
    $composeArgs += @('--env-file', $envFile)
}

if (-not $Coordinator -or -not $DataVersion) {
    $settings = @{}
    $environment = docker compose @composeArgs config --environment
    if ($LASTEXITCODE -ne 0) { throw 'Could not read the Compose environment.' }
    foreach ($line in $environment) {
        if ($line -match '^(COORDINATOR|COORDINATOR_HOST|COORDINATOR_PORT|DATA_VERSION)=(.*)$') {
            $settings[$Matches[1]] = $Matches[2]
        }
    }
    if (-not $Coordinator) {
        $Coordinator = $settings['COORDINATOR']
        if (-not $Coordinator -and $settings['COORDINATOR_HOST']) {
            $port = $settings['COORDINATOR_PORT']
            if (-not $port) { $port = '50051' }
            $Coordinator = "$($settings['COORDINATOR_HOST']):$port"
        }
    }
    if (-not $DataVersion) { $DataVersion = $settings['DATA_VERSION'] }
}

if ([string]::IsNullOrWhiteSpace($Coordinator)) {
    throw 'Set COORDINATOR_HOST in .env or pass -Coordinator.'
}
if ($DataVersion -cnotmatch '^nuscenes-mini-[a-f0-9]{64}$') {
    throw 'Set DATA_VERSION in .env to the version printed by prepare-data, or pass -DataVersion.'
}

$previousCoordinator = $env:COORDINATOR
$env:COORDINATOR = $Coordinator

try {
    $running = docker compose @composeArgs ps --status running --quiet worker
    if ($LASTEXITCODE -ne 0) { throw 'Could not check local workers.' }

    $prepareArgs = @('--expected-version', $DataVersion)
    if ($AllClasses) { $prepareArgs += '--all-classes' }
    if ($running) { $prepareArgs += '--check-only' }

    docker compose @composeArgs run --build --rm prepare-data @prepareArgs
    if ($LASTEXITCODE -ne 0) { throw 'Data verification failed. Local workers were not started.' }

    docker compose @composeArgs up -d --build --wait --wait-timeout 60 --scale "worker=$Workers" worker
    if ($LASTEXITCODE -ne 0) { throw 'Could not start healthy workers.' }
}
finally {
    $env:COORDINATOR = $previousCoordinator
}
