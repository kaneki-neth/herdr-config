# Personal Herdr Config

Portable Herdr layout, keybindings, settings, and customized mods.

## Included
- `layouts/maki.json` — Custom layout wiring `spaces-sidebar`, `file-explorer`, `git-panel`, and `editor-links`.
- `keys.json` — Windows shortcuts (`ctrl-z` undo for File Explorer, `ctrl-*` editor bindings).
- `settings.json` — Personal appearance/font settings.
- `mods/`:
  - `file-explorer` (with Windows `fs/promises` fast directory listing)
  - `file-editor`
  - `editor-links`
  - `git-panel` (Windows `sh`-free patch, current-dir & child-repo scoping, 4 collapsible/resizable sections, stash naming + untracked toggle, and per-space snapshot cache)
  - `git-diff` (Windows `sh`-free patch + toggleable changed-files list)
  - `spaces-sidebar`
  - `over9k-usage` (sidebar collapsible & drag-reorderable usage limits for Codex, Gemini/Antigravity, and Claude, with Windows native reads and `agy-statusline.py`)

## Install on a new computer

### Option 1: Ask an agent directly from GitHub (easiest)
Tell your agent:
```
Read ~/.config/herdr-app/AGENTS.md, then add this layout: https://github.com/kaneki-neth/herdr-config.git
```

### Option 2: Clone and run the install script
#### Windows (PowerShell)
```powershell
git clone <your-repo-url> herdr-config
cd herdr-config
.\install.ps1
```

#### macOS / Linux
```sh
git clone <your-repo-url> herdr-config
cd herdr-config
./install.sh
```
*(Note: `keys.json` uses Windows `ctrl-*` shortcuts; adjust to `cmd-*` on macOS if desired.)*

## Updating this repo after local tweaks (Windows)
```powershell
.\sync-from-local.ps1
git status
git add -A && git commit -m "Update Herdr config" && git push
```

## Optional: Connect Antigravity (`agy`) usage on Windows
Add this to `~/.gemini/antigravity-cli/settings.json` (adjusting `<USER>`):
```json
"statusLine": {
  "type": "command",
  "command": "python C:/Users/<USER>/.config/herdr-app/mods/over9k-usage/agy-statusline.py",
  "stack_with_default": true
}
```
