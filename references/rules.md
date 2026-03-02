# Default Rules

## File type categories

- Images: jpg, jpeg, png, gif, bmp, tiff, webp, heic, svg
- Videos: mp4, mov, mkv, avi, webm, m4v
- PDFs: pdf
- Archives: zip, rar, 7z, tar, gz, tgz, bz2, xz
- Installers: dmg, iso, xip
- Text: txt, md, rtf, log
- Data: json, yaml, yml, toml
- Affinity: af
- Other: files with no extension or unknown extensions

## Folder categories (default)

- Media: images/videos/ai-generated/stickers/media-named folders
- Apps: app-related folders (e.g., codex, x-algorithm)
- Projects: project or repo folders
- Docs: documents folders (pdfs, text)
- Temp: tmp, temp
- Archives: archives
- Data: data
- Other: anything else

## Heuristics

- If folder name includes `image`, `img`, `photo` -> Media
- If includes `video`, `movie` -> Media
- If includes `temp`, `tmp` -> Temp
- If includes `archive` -> Archives
- If includes `doc`, `pdf` -> Docs
- If includes `data` -> Data
