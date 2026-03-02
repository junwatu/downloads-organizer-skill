---
name: downloads-organizer
description: Organize a directory (especially Downloads) by file type and optionally move folders into contextual categories without merging. Use when the user asks to clean up, arrange, or manage files/folders into type-based or contextual folders.
---

# Downloads Organizer

## Workflow

1. Confirm the target directory and whether folders should be moved.
2. Choose or confirm category rules:
   - File type categories (e.g., Images, Videos, PDFs, Archives, Installers, Text, Data, Other).
   - Folder categories (e.g., Media, Apps, Projects, Docs, Temp, Archives, Data, Other).
3. Enforce **no-merge** behavior:
   - If a destination folder exists, create a suffixed destination (e.g., `Name (1)`) to avoid merging.
4. Run the organizer script and report what was done.

## Script

Use `scripts/organize_downloads.py`.

### Parameters

- `--path` (required): directory to organize.
- `--move-folders` (optional): move folders into contextual categories.
- `--dry-run` (optional): show actions without moving.

### Notes

- The script only moves files by extension; folders are moved by rules and heuristics.
- No merges: when destination exists, it appends ` (n)`.

## Rules Reference

For default category rules and heuristics, see `references/rules.md`.
