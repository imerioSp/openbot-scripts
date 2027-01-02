#!/usr/bin/env bash
# sleev-gateway-watchdog.sh — keeps the Sleev gateway alive on servers without
# a service manager. The gateway stops after ~5 min without traffic; this loop
# pings it every 60 s so it stays up, and restarts it if it goes down.
# Run detached: setsid nohup bash sleev-gateway-watchdog.sh >/tmp/opencode/sleev-watchdog.log 2>&1 &
# Stop: pkill -f sleev-gateway-watchdog.sh

PORT="${PORT:-17321}"
export PATH="/data/tools/node/bin:/data/.local/bin:$PATH"

while true; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:${PORT}/" 2>/dev/null)
  if [ "$code" != "400" ] && [ "$code" != "200" ]; then
    echo "$(date -u +%FT%TZ) gateway down (http ${code:-none}), restarting"
    sleev gateway start >/dev/null 2>&1
    sleep 3
  fi
  sleep 60
done
