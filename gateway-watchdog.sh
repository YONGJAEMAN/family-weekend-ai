#!/bin/bash
# Simple watchdog: ensure openclaw gateway is running, restart if not.
LOG=/tmp/openclaw/watchdog.log
timestamp(){ date +"%F %T"; }
mkdir -p /tmp/openclaw
if pgrep -f openclaw-gateway >/dev/null 2>&1; then
  echo "$(timestamp) - gateway running" >> "$LOG"
  exit 0
else
  echo "$(timestamp) - gateway not running, starting" >> "$LOG"
  openclaw gateway start >> "$LOG" 2>&1
  sleep 2
  if pgrep -f openclaw-gateway >/dev/null 2>&1; then
    echo "$(timestamp) - gateway started" >> "$LOG"
    exit 0
  else
    echo "$(timestamp) - failed to start gateway" >> "$LOG"
    exit 1
  fi
fi
