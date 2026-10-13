#!/bin/zsh
# Finder starts with a smaller PATH than an interactive terminal.
export PATH="/opt/homebrew/bin:/usr/local/bin:/Library/Frameworks/Python.framework/Versions/3.12/bin:${PATH:-/usr/bin:/bin}"
TASK_ROOT="${0:A:h}"
cd "$TASK_ROOT" || exit 1
TASK_PYTHON=""
if [[ -n "${ANTI_FIMI_PYTHON:-}" ]]; then
  TASK_PYTHON="$ANTI_FIMI_PYTHON"
else
  for TASK_CANDIDATE in python3.12 python3.13 python3.11 python3.10 python3; do
    if command -v "$TASK_CANDIDATE" >/dev/null 2>&1 && "$TASK_CANDIDATE" -c 'import sys; sys.exit(sys.version_info < (3, 10))' >/dev/null 2>&1; then
      TASK_PYTHON="$(command -v "$TASK_CANDIDATE")"
      break
    fi
  done
fi
if [[ -z "$TASK_PYTHON" ]]; then
  print 'Python 3.10 이상이 필요합니다. Python 3.12를 설치한 뒤 다시 실행하세요.'
  read 'TASK_REPLY?Enter를 누르면 닫습니다. '
  exit 1
fi
exec "$TASK_PYTHON" "$TASK_ROOT/start_macos.py" --prepare-only "$@"
