#!/bin/bash
# Loop indefinitely for restart/can-die tests
NAME="${1:-worker}"
DELAY="${2:-1}"

i=0
while true; do
  echo "[$NAME] iteration $i"
  sleep "$DELAY"
  i=$((i+1))
done
