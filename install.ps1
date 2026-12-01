$ErrorActionPreference = 'Stop'

$Repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$Target = Join-Path $HOME '.config\herdr-app'

New-Item -ItemType Directory -Force (Join-Path $Target 'layouts'), (Join-Path $Target 'mods') | Out-Null

# Copy layout
Copy-Item -Force (Join-Path $Repo 'layouts\personal.json') (Join-Path $Target 'layouts\personal.json')

# Copy keys and settings
Copy-Item -Force (Join-Path $Repo 'keys.json') (Join-Path $Target 'keys.json')
Copy-Item -Force (Join-Path $Repo 'settings.json') (Join-Path $Target 'settings.json')

# Copy mods (replace each custom mod cleanly so stale files don't linger)
Get-ChildItem -Directory (Join-Path $Repo 'mods') | ForEach-Object {
    $dest = Join-Path $Target "mods\$($_.Name)"
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force $_.FullName $dest
}

Write-Host "Installed Herdr layout, mods, keys.json, and settings.json into $Target"

# Switch to personal layout if herdr-app is installed and running
if (Get-Command herdr-app -ErrorAction SilentlyContinue) {
    try {
        herdr-app do layout.switch --name personal 2>$null
        Write-Host "Switched active layout to 'personal'."
    } catch {
        Write-Host "Start Herdr and press Ctrl+Shift+L (or run: herdr-app do layout.switch --name personal)."
    }
}
