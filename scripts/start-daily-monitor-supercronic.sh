#!/usr/bin/env bash

set -euo pipefail
umask 077

market="${1:-}"
case "$market" in
  hk | us) ;;
  *)
    echo "用法：scripts/start-daily-monitor-supercronic.sh {hk|us}" >&2
    exit 2
    ;;
esac

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(cd "$script_dir/.." && pwd -P)"
cd "$repo_root"

export DAILY_MONITOR_BRANCH="${DAILY_MONITOR_BRANCH:-main}"
export DAILY_MONITOR_STATE_DIR="${DAILY_MONITOR_STATE_DIR:-$(dirname "$repo_root")/.ai-berkshire-runtime/daily-monitor}"
export GIT_TERMINAL_PROMPT=0

if [[ ! "${SERVERCHAN_SENDKEY:-}" =~ [^[:space:]] ]]; then
  echo "错误：请为 Supercronic 启动进程设置 SERVERCHAN_SENDKEY。" >&2
  exit 1
fi

supercronic_bin="${SUPERCRONIC_BIN:-supercronic}"
if ! command -v "$supercronic_bin" >/dev/null; then
  echo "错误：未找到 Supercronic。请设置 SUPERCRONIC_BIN。" >&2
  exit 1
fi

# One timezone and one scheduler lock per market.
mkdir -p "$DAILY_MONITOR_STATE_DIR"
exec flock --nonblock --no-fork "$DAILY_MONITOR_STATE_DIR/supercronic-$market.lock" \
  "$supercronic_bin" "$script_dir/daily-monitor-$market.crontab"
