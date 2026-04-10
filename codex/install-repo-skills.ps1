param(
    [switch]$Force
)

$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot
$sourceRoot = Join-Path $repoRoot "codex\\skills"
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME ".codex" }
$targetRoot = Join-Path $codexHome "skills"

if (-not (Test-Path $sourceRoot)) {
    throw "Source skill directory not found: $sourceRoot"
}

New-Item -ItemType Directory -Force -Path $targetRoot | Out-Null

Get-ChildItem -Path $sourceRoot -Directory | ForEach-Object {
    $target = Join-Path $targetRoot $_.Name
    if ((Test-Path $target) -and -not $Force) {
        Write-Host "Skip existing skill: $($_.Name) (use -Force to overwrite)"
        return
    }

    if (Test-Path $target) {
        Remove-Item -Recurse -Force -LiteralPath $target
    }

    Copy-Item -Recurse -Force -LiteralPath $_.FullName -Destination $target
    Write-Host "Installed skill: $($_.Name)"
}

Write-Host "Repo skills copied to $targetRoot"
