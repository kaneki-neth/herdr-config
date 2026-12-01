# Maki Herdr Layout

A Windows-ready Herdr layout combining folder-grouped spaces, a fast Material-icon file explorer, an inline multi-tab file editor with terminal link handling, a 4-section collapsible Git panel scoped to the current directory, and a side-by-side Git diff viewer with a toggleable files list.

## What you see

- **Left sidebar (`268 px`, `chrome` background):** `workspace-chrome` header, `spaces-sidebar` (spaces grouped into foldable project/client folders with agent counts and worktree nesting), `agents` list, `over9k-usage` (`usage` block, collapsible & drag-reorderable usage limits for Codex, Gemini/Antigravity, and Claude), and `workspace-chrome` footer.
- **Center workspace:** `tabs` bar (`42 px`) over the active tab's terminal/mod panes (`10 px` radius, `border` / `accent` focus frame, `30 px` `pane` header), plus `workspace-status` bar (`28 px`) at the bottom.
- **Right panel (`368 px`, toggled from the tab bar):** A stack switching between:
  - **Files (`file-explorer`):** Lazy directory tree with Material Icon Theme icons, Git change/ignored indicators, and right-click file actions.
  - **Changes (`git-panel`):** Repo selector/chips, Fetch/Pull/Push bar, branch picker, pinned commit message bar, and four collapsible, drag-resizable sections in order: **Staged**, **Changes**, **Stash**, and **Commits**.

## How it behaves

- **Spaces (`spaces-sidebar`):** Group spaces into foldable folders, drag to reorder or file spaces, and see agent attention badges (`working`, `blocked`, `done`, `idle`) even when folders are collapsed.
- **Files (`file-explorer`):** Expand folders via `fs/promises` on Windows (instant, no PowerShell spin-up per click). Single-click opens a temporary tab in `file-editor`; double-click pins/keeps it; drag onto a terminal pastes its path; `Ctrl+Z` undoes the last move/rename within 5 minutes.
- **Editor (`file-editor` + `editor-links`):** Ctrl-click file paths in terminals or click files in Files to edit beside the terminal. Supports tabs, pinning, Markdown/CSV/SVG/HTML/PDF/image previews, Git change ruler, and Windows `Ctrl+*` editor shortcuts (`Ctrl+S` save, `Ctrl+F` find, `Ctrl+W` close tab, `Ctrl+Shift+V` preview, etc.).
- **Git Panel (`git-panel`):** Only shows repositories at or inside the current working directory (never parent/enclosing repos). Caches per-space snapshots in memory so switching spaces restores immediately. Clicking a section header folds it; dragging dividers resizes sections (double-click resets). Stashing prompts for an optional stash name and an **Include untracked files** checkbox.
- **Git Diff (`git-diff`):** Opens as a split pane when clicking files/commits/stashes in Git Panel or choosing **Open Diff** in Files. Press `B` or click the list icon in the header to toggle the left changed-files sidebar.

## Built from

- **Layout:** `layouts/maki.json` (cloned from `main` with `spaces` → `spaces-sidebar`, `files` → `file-explorer`, `changes` → `git-panel`, and root `link_handlers: ["editor-links"]`).
- **Mods:** `mods/file-explorer/`, `mods/file-editor/`, `mods/editor-links/`, `mods/git-panel/`, `mods/git-diff/`, `mods/spaces-sidebar/`, `mods/over9k-usage/`.
- **Keys & settings:** `keys.json` (global `ctrl-z` for `file-explorer.undo`, plus `mod:file-editor` and `mod:file-editor > Input` Windows `ctrl-*` bindings) and `settings.json`.
- **Programs used:** `git`, `powershell.exe` (external apps/file metadata on Windows), `hc` (machine list in `spaces-sidebar`), `herdr-app` (creating spaces in folders), and optional `gh`, `claude`/`codex`, `ddev`/`docker`, Poppler, ImageMagick, Python 3 + headless Chromium for optional features.

## Watch out

- `git-panel` and `git-diff` are patched to run natively on Windows without requiring `sh` or `env` on `PATH` (while preserving Unix/remote `sh` paths).
- `git-panel` runs `git stash push` without `--literal-pathspecs` so `--include-untracked` properly stashes and removes untracked files.
- Binding `ctrl-z` globally in `keys.json` intercepts `Ctrl+Z` before terminal programs see it.
- On macOS, change the `ctrl-*` bindings in `keys.json` to `cmd-*` if you prefer macOS shortcuts.

## Done when

- `herdr-app check` passes on all 7 mods (`file-explorer`, `file-editor`, `editor-links`, `git-panel`, `git-diff`, `spaces-sidebar`, `over9k-usage`).
- `herdr-app do layout.switch --name maki` activates the layout with `herdr-app status` reporting `"errors": []`.
- Expanding a folder in Files is instant; clicking a file opens `file-editor`; opening Changes shows the 4 collapsible, resizable sections scoped to the current directory; clicking a changed file opens `git-diff` with the toggleable list button.
