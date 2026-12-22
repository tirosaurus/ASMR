#!/bin/bash
# uso: sim.sh "patron de dispositivo" carpeta
APP=$1; PAT=$2; OUT=out/$3; mkdir -p "$OUT"
UD=$(xcrun simctl list devices available | grep -E "$PAT" | tail -1 | grep -oE '[0-9A-F-]{36}')
[ -z "$UD" ] && { xcrun simctl list devices available > "$OUT/dispositivos.txt"; exit 0; }
xcrun simctl list devices | grep "$UD" > "$OUT/dispositivo.txt"
xcrun simctl boot "$UD"; xcrun simctl bootstatus "$UD" -b
xcrun simctl install "$UD" "$APP"
xcrun simctl launch --console-pty "$UD" com.opendissect.app -AppleLanguages "(es)" -AppleLocale es_ES > "$OUT/consola.log" 2>&1 &
n=0
for i in $(seq 1 110); do
  sleep 4
  c=$(grep -c '"paso"' "$OUT/consola.log")
  [ "$i" = 1 ] && xcrun simctl io "$UD" screenshot --type=jpeg "$OUT/arranque.jpg"
  if [ "$c" -gt "$n" ]; then n=$c; xcrun simctl io "$UD" screenshot --type=jpeg "$OUT/paso$n.jpg"; fi
  grep -q '"fin"' "$OUT/consola.log" && break
done
xcrun simctl io "$UD" screenshot --type=jpeg "$OUT/final.jpg"
cp ~/Library/Logs/DiagnosticReports/*App* "$OUT/" 2>/dev/null
xcrun simctl shutdown "$UD"; exit 0
