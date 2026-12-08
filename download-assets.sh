#!/usr/bin/env bash
# Downloads every image used by the redesign from the live cvdentalcare.com into assets/img/.
# For doctor photos it tries the full-size original first, then the 300px version.
# Run once from this folder:  bash download-assets.sh
set -u
cd "$(dirname "$0")/assets/img"
ok=0; fail=0
while IFS= read -r line; do
  [ -z "$line" ] && continue
  IFS='|' read -r -a parts <<< "$line"
  file="${parts[0]}"; got=""
  for url in "${parts[@]:1}"; do
    if curl -fsSL -A "Mozilla/5.0" --retry 2 -o "$file.tmp" "$url"; then
      mv "$file.tmp" "$file"; got="$url"; break
    fi
  done
  rm -f "$file.tmp"
  if [ -n "$got" ]; then echo "✓ $file  ←  $got"; ok=$((ok+1)); else echo "✗ $file (not found)"; fail=$((fail+1)); fi
done < assets.txt
echo "Done: $ok downloaded, $fail failed."
