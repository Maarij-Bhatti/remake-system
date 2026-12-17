#!/bin/zsh
# usage: new_project.sh "<video folder>"   -> makes the standard layout and copies the templates in. Changes nothing that exists.
set -e; D="$1"; SYS="${0:A:h:h}"
mkdir -p "$D"/{rea-breakdown/side-by-side,masters,startframes,clips,edit,qc}
for f in brief-intake look-card shot-plan voices qc-table batch-readme; do
  ext=md; [[ $f == voices ]] && ext=json
  [[ -e "$D/$f.$ext" ]] || cp "$SYS/templates/$f.$ext" "$D/$f.$ext"
done
echo "ready: $D"
