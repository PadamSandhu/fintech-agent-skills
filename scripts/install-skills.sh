#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="all"
DEST="$(pwd)"

usage() {
  cat <<EOF
Usage: $(basename "$0") [--target codex|claude|cursor|agy|all] [--dest /path/to/project]

Installs fintech-agent-skills SKILL.md modules into your project workspace:
  codex  -> <dest>/.codex/skills/
  claude -> <dest>/.claude/skills/
  cursor -> <dest>/.cursor/skills/
  agy    -> <dest>/.agent/skills/
  all    -> installs into .agents/skills/ and agent-specific skill directories
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      if [[ $# -lt 2 || -z "${2:-}" ]]; then
        echo "Missing value for --target" >&2
        usage >&2
        exit 1
      fi
      TARGET="$2"
      shift 2
      ;;
    --dest)
      if [[ $# -lt 2 || -z "${2:-}" ]]; then
        echo "Missing value for --dest" >&2
        usage >&2
        exit 1
      fi
      DEST="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

install_into() {
  local dir="$1"
  mkdir -p "$dir"
  cp -R "$REPO_ROOT/skills/"* "$dir/"
  echo "[ok] Installed 12 fintech agent skills into $dir"
}

case "$TARGET" in
  codex)  install_into "$DEST/.codex/skills" ;;
  claude) install_into "$DEST/.claude/skills" ;;
  cursor) install_into "$DEST/.cursor/skills" ;;
  agy)    install_into "$DEST/.agent/skills" ;;
  all)
    install_into "$DEST/.agents/skills"
    install_into "$DEST/.codex/skills"
    install_into "$DEST/.claude/skills"
    install_into "$DEST/.cursor/skills"
    install_into "$DEST/.agent/skills"
    ;;
  *)
    echo "Unsupported --target '$TARGET'. Expected: codex, claude, cursor, agy, or all." >&2
    exit 1
    ;;
esac
