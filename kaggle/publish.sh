#!/bin/zsh
# Push latest remote-roles.csv to Kaggle (create on first run, new version after).
set -e
D="$(cd "$(dirname "$0")" && pwd)"
set -a; . "$HOME/.config/jhd/kaggle.env"; set +a
K="$HOME/.venvs/kaggle/bin/kaggle"
cp "$D/../data/remote-roles.csv" "$D/remote-roles.csv"
if "$K" datasets status deepanshuudhwani/remote-ai-training-jobs-pay >/dev/null 2>&1; then
  "$K" datasets version -p "$D" -m "Snapshot $(date +%F)" -q
else
  "$K" datasets create -p "$D" -u -q
fi
