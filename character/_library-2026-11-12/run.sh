#!/bin/sh
# Starts one Higgsfield Nano Banana 2.1 job per line of jobs.tsv (name, kind, description) and records
# "name<TAB>job_id" in ids.tsv. Full CLI output is kept in run.log — never filtered (a filtered run once
# hid the job ids and got charged twice). Skips names already in ids.tsv, so a rerun never pays twice.
H=/c/Users/owner/AppData/Roaming/npm/higgsfield
BODY_REF=474ba12c-18ad-4f21-b19f-65fb97be551d   # master-on-white.jpg (approved full body)
FACE_REF=192d33eb-ea80-4ef0-a5cd-1ca80f1d3be6   # kit-default base.png on white (approved front sprite)
cd "$(dirname "$0")"; touch ids.tsv
SAME="The exact same character as the reference image: same face, same glasses, same hair, same big-head caricature proportions with the head as large relative to the body as in the reference, same outfit (black zip jacket, white t-shirt, black pants, white sneakers), same art style and lighting."
while IFS="$(printf '\t')" read -r name kind desc; do
  [ -z "$name" ] && continue
  grep -q "^$name	" ids.tsv && continue
  if [ "$kind" = body ]; then
    P="$SAME New pose: $desc. Full body from head to shoes, centered, plain pure white background."; REF=$BODY_REF; AR=2:3
  else
    P="Edit the reference image. Keep everything identical: same character, same pose, same framing, same size and position, same lighting, same white background. Change only the face: $desc."; REF=$FACE_REF; AR=auto
  fi
  out=$($H generate create nano_banana_2_1 --prompt "$P" --image $REF --aspect-ratio $AR --resolution 2k < /dev/null 2>&1)
  echo "== $name: $out" >> run.log
  id=$(printf '%s\n' "$out" | grep -oE '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}' | head -1)
  if [ -n "$id" ]; then printf '%s\t%s\n' "$name" "$id" >> ids.tsv; else echo "FAILED $name (see run.log)"; fi
done < jobs.tsv
wc -l < ids.tsv
