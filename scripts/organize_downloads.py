#!/usr/bin/env python3
"""Organize a directory by file type and optional folder categories without merging."""
from __future__ import annotations
import argparse
from pathlib import Path
import shutil

FILE_CATEGORIES = {
    'Images': {'jpg','jpeg','png','gif','bmp','tiff','webp','heic','svg'},
    'Videos': {'mp4','mov','mkv','avi','webm','m4v'},
    'PDFs': {'pdf'},
    'Archives': {'zip','rar','7z','tar','gz','tgz','bz2','xz'},
    'Installers': {'dmg','iso','xip'},
    'Text': {'txt','md','rtf','log'},
    'Data': {'json','yaml','yml','toml'},
    'Affinity': {'af'},
}

FOLDER_CATEGORIES = {
    'Media': {'images','videos','video','ai_generated','stiker','minji','girl.in.greenriver','v.fam','tpa tlekung'},
    'Apps': {'codex','clawdbot','x-algorithm','x-algorithm-system-prompt'},
    'Projects': {'infographic-nbp-griddb','r2'},
    'Temp': {'tmp'},
    'Archives': {'archives'},
    'Data': {'data'},
    'Docs': {'pdfs','text'},
    'Other': set(),
}

CATEGORY_DIRS = list(FILE_CATEGORIES.keys()) + list(FOLDER_CATEGORIES.keys()) + ['Other']


def file_target(file: Path) -> str:
    ext = file.suffix.lower().lstrip('.')
    if not ext:
        return 'Other'
    for cat, exts in FILE_CATEGORIES.items():
        if ext in exts:
            return cat
    return ext.upper()


def folder_target(folder: Path) -> str:
    name_key = folder.name.lower()
    for cat, keys in FOLDER_CATEGORIES.items():
        if name_key in keys:
            return cat
    if 'image' in name_key or 'img' in name_key or 'photo' in name_key:
        return 'Media'
    if 'video' in name_key or 'movie' in name_key:
        return 'Media'
    if 'temp' in name_key or 'tmp' in name_key:
        return 'Temp'
    if 'archive' in name_key:
        return 'Archives'
    if 'doc' in name_key or 'pdf' in name_key:
        return 'Docs'
    if 'data' in name_key:
        return 'Data'
    return 'Other'


def safe_dest(dest_dir: Path, name: str, is_dir: bool) -> Path:
    dest = dest_dir / name
    if not dest.exists():
        return dest
    i = 1
    while True:
        candidate = dest_dir / f"{name} ({i})"
        if not candidate.exists():
            return candidate
        i += 1


def move_item(src: Path, dest: Path, dry_run: bool):
    if dry_run:
        print(f"DRY-RUN: {src} -> {dest}")
        return
    shutil.move(str(src), str(dest))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--path', required=True)
    ap.add_argument('--move-folders', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    base = Path(args.path).expanduser().resolve()
    if not base.is_dir():
        raise SystemExit(f"Not a directory: {base}")

    # Ensure category dirs exist
    for cat in set(CATEGORY_DIRS):
        (base / cat).mkdir(exist_ok=True)

    category_dirs = { (base / cat).resolve() for cat in set(CATEGORY_DIRS) }

    for p in list(base.iterdir()):
        if p.resolve() in category_dirs:
            continue
        if p.is_file():
            dest_dir = base / file_target(p)
            dest = safe_dest(dest_dir, p.name, is_dir=False)
            move_item(p, dest, args.dry_run)
        elif p.is_dir() and args.move_folders:
            dest_dir = base / folder_target(p)
            dest = safe_dest(dest_dir, p.name, is_dir=True)
            move_item(p, dest, args.dry_run)


if __name__ == '__main__':
    main()
