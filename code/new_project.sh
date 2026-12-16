#!/usr/bin/env bash
# Create the standard folder skeleton for a new video project.
# Usage: bash code/new_project.sh project-name [parent-folder]
set -euo pipefail

if [ "$#" -lt 1 ] || [ "$#" -gt 2 ]; then
  echo "Usage: bash code/new_project.sh project-name [parent-folder]" >&2
  exit 2
fi

NAME="$1"
PARENT="${2:-.}"
TARGET="$PARENT/$NAME"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TEMPLATES_DIR="$SCRIPT_DIR/../templates"

case "$NAME" in
  *"/"*|*\\*|"")
    echo "ERROR: project name must not contain / or be empty." >&2
    exit 2
    ;;
esac

if [ -e "$TARGET" ]; then
  echo "ERROR: $TARGET already exists; refusing to overwrite. Use another name." >&2
  exit 1
fi

mkdir -p "$TARGET/00_brief" \
         "$TARGET/01_script" \
         "$TARGET/02_storyboard" \
         "$TARGET/03_assets/raw" \
         "$TARGET/03_assets/audio" \
         "$TARGET/03_assets/music" \
         "$TARGET/03_assets/fonts" \
         "$TARGET/04_edit" \
         "$TARGET/05_subtitles" \
         "$TARGET/06_exports" \
         "$TARGET/07_qa/frames" \
         "$TARGET/07_qa/logs"

copy_if_present() {
  src="$1"; dst="$2"
  if [ -f "$src" ]; then cp "$src" "$dst"; echo "  + $dst"; fi
}

echo "Created project skeleton: $TARGET"
copy_if_present "$TEMPLATES_DIR/brief.md" "$TARGET/00_brief/brief.md"
copy_if_present "$TEMPLATES_DIR/script.md" "$TARGET/01_script/script.md"
copy_if_present "$TEMPLATES_DIR/shot-list.csv" "$TARGET/02_storyboard/shot-list.csv"
copy_if_present "$TEMPLATES_DIR/qa-checklist.md" "$TARGET/07_qa/qa-checklist.md"

echo ""
echo "Structure:"
find "$TARGET" | sort
