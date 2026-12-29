#!/usr/bin/env bash
# Puts the three released programs into one ZIP: build.sh <version>. Needs gh, or the files
# already in parts/. A file whose checksum isn't the one in parts.txt stops it.
set -euo pipefail
cd "$(dirname "$0")"
name="aeri-all-in-one-$1"; rm -rf "out/$name" "out/$name.zip"; mkdir -p parts "out/$name"
while read -r folder repo file release sha; do
  [[ $folder == \#* || -z $folder ]] && continue
  [[ -f parts/$file ]] || gh release download "$release" -R "$repo" -p "$file" -D parts
  echo "$sha *parts/$file" | sha256sum -c -
  mkdir -p "out/$name/$folder"; cp "parts/$file" "out/$name/$folder/"
done < <(tr -d "\r" < parts.txt)
cp package/look.ron "out/$name/Aeri/"
cp package/*.cmd LICENSE README.md SOURCES.md "out/$name/"
(cd out && powershell -NoProfile -Command "Compress-Archive '$name' '$name.zip'" && sha256sum "$name.zip" > "$name.zip.sha256")
