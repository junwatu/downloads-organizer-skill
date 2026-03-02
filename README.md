# downloads-organizer

Organize a directory (especially `~/Downloads`) by file type, and optionally move folders into contextual categories.

This skill is intended for Codex and includes a Python script that performs deterministic file/folder organization with **no merge** behavior.

## Features

- Categorizes files by extension (`Images`, `Videos`, `PDFs`, `Archives`, etc.)
- Optionally categorizes folders (`Media`, `Apps`, `Projects`, `Docs`, etc.)
- Supports dry-run mode before making changes
- Prevents merges by creating suffixed destinations like `Name (1)`, `Name (2)`

## Repository Layout

```text
downloads-organizer/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── rules.md
└── scripts/
    └── organize_downloads.py
```

## Requirements

- Python 3.9+

## Usage

Run directly with Python:

```bash
python3 scripts/organize_downloads.py --path ~/Downloads --dry-run
```

Apply changes (files only):

```bash
python3 scripts/organize_downloads.py --path ~/Downloads
```

Apply changes and move folders too:

```bash
python3 scripts/organize_downloads.py --path ~/Downloads --move-folders
```

## CLI Options

- `--path` (required): target directory to organize
- `--move-folders` (optional): move folders into contextual categories
- `--dry-run` (optional): print planned operations without moving anything

## Default Rules

Default categories and folder heuristics are documented in:

- [`references/rules.md`](references/rules.md)

## No-Merge Behavior

If the destination already contains an item with the same name, the script does not merge or overwrite.
Instead, it creates a unique target name, for example:

- `report.pdf` -> `PDFs/report.pdf`
- If already exists -> `PDFs/report.pdf (1)`

## Using as a Codex Skill

1. Place this folder under your Codex skills directory.
2. Ensure `SKILL.md` is present at the root.
3. Ask Codex to organize a directory by type (with optional folder moves).

The skill instructions are defined in [`SKILL.md`](SKILL.md).
