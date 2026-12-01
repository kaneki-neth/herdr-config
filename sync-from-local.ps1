$ErrorActionPreference = 'Stop'

$Repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$Source = Join-Path $HOME '.config\herdr-app'

Copy-Item -Force (Join-Path $Source 'layouts\personal.json') (Join-Path $Repo 'layouts\personal.json')
Copy-Item -Force (Join-Path $Source 'keys.json') (Join-Path $Repo 'keys.json')
Copy-Item -Force (Join-Path $Source 'settings.json') (Join-Path $Repo 'settings.json')

$Mods = @('file-explorer', 'file-editor', 'editor-links', 'git-panel', 'git-diff', 'spaces-sidebar')
foreach ($m in $Mods) {
    $srcMod = Join-Path $Source "mods\$m"
    $dstMod = Join-Path $Repo "mods\$m"
    if (Test-Path $srcMod) {
        if (Test-Path $dstMod) { Remove-Item -Recurse -Force $dstMod }
        Copy-Item -Recurse -Force $srcMod $dstMod
    }
}

Write-Host "Synced local Herdr config into $Repo. Run 'git status' to review changes."
