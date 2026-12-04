#!/usr/bin/env bash
set -euo pipefail

OUT="${1:-Linux/command_outputs.txt}"
mkdir -p "$(dirname "$OUT")"

{
  echo "LINUX SYSTEM COMMAND OUTPUTS"
  echo "Captured: $(date)"
  echo
  for cmd in whoami pwd date hostname "uname -a" ls "df -h" "free -h"; do
    echo "\$ $cmd"
    # Execute each fixed command and preserve its real output.
    case "$cmd" in
      "uname -a") uname -a ;;
      "df -h") df -h ;;
      "free -h") free -h ;;
      *) "$cmd" ;;
    esac
    echo
  done
} | tee "$OUT"

echo "Saved actual command output to: $OUT"
