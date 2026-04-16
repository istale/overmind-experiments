#!/bin/bash
set -e
export PATH="$PATH:/home/istale/go/bin"
export TMUX_TMPDIR="/tmp"
cd /home/istale/.openclaw/workspace-coding-agent/projects/overmind/experiments/delta_smoke_test
chmod +x test_loop.sh
python3 run_tests.py "$@" 2>&1
