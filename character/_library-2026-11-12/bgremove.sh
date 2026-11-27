#!/bin/sh
# Higgsfield Image Background Remover (1 credit each) on every raw/*.png. Resumable: uploads → up.tsv,
# jobs → bg_ids.tsv, results → bg_urls.tsv; anything already recorded is skipped, so a rerun never pays twice.
# Full CLI output goes to bg.log (never filtered — see memory higgsfield-cli-lessons).
H=/c/Users/owner/AppData/Roaming/npm/higgsfield
cd "$(dirname "$0")"; touch up.tsv bg_ids.tsv bg_urls.tsv
UUID='[0-9a-f]\{8\}-[0-9a-f]\{4\}-[0-9a-f]\{4\}-[0-9a-f]\{4\}-[0-9a-f]\{12\}'
for f in raw/*.png; do n=$(basename "$f" .png)
  grep -q "^$n	" up.tsv && continue
  out=$($H upload create "$f" 2>&1); echo "== up $n: $out" >> bg.log
  id=$(printf '%s\n' "$out" | grep -o "$UUID" | head -1); [ -n "$id" ] && printf '%s\t%s\n' "$n" "$id" >> up.tsv
done
for round in 1 2 3 4 5 6 7; do
  started=0
  while IFS="$(printf '\t')" read -r n up; do
    grep -q "^$n	" bg_ids.tsv && continue
    [ $started -ge 8 ] && break
    out=$($H generate create image_background_remover --image "$up" < /dev/null 2>&1); echo "== bg $n: $out" >> bg.log
    id=$(printf '%s\n' "$out" | grep -o "$UUID" | head -1)
    if [ -n "$id" ]; then printf '%s\t%s\n' "$n" "$id" >> bg_ids.tsv; started=$((started + 1)); else break; fi
  done < up.tsv
  while IFS="$(printf '\t')" read -r n id; do
    grep -q "^$n	" bg_urls.tsv && continue
    u=$($H generate wait "$id" --timeout 6m < /dev/null 2>&1 | grep -oE 'https://[^ ]+\.(png|webp|jpg)' | grep -v _min | head -1)
    [ -n "$u" ] && printf '%s\t%s\n' "$n" "$u" >> bg_urls.tsv
  done < bg_ids.tsv
  echo "round $round: jobs $(wc -l < bg_ids.tsv), done $(wc -l < bg_urls.tsv)"
  [ "$(wc -l < bg_urls.tsv)" -ge "$(ls raw/*.png | wc -l)" ] && break
done
