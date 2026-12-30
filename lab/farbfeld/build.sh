#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
cd "$(dirname "$0")/../.."
lab=$PWD/lab/farbfeld
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
if [[ ${1:-} == --ci ]]; then
  export MODULE_INCLUDE=$tmp
  base=https://raw.githubusercontent.com/xbmc/xbmc/d686683a55d50e576dd282f53fb2bf9914931b38
  while read -r hash file; do
    mkdir -p "$tmp/$(dirname "$file")"
    curl -fsSL --retry 2 "$base/xbmc/addons/kodi-dev-kit/include/$file" -o "$tmp/$file"
  done < "$lab/headers.sha256"
fi
(cd "${MODULE_INCLUDE:?chemin absolu vers kodi-dev-kit/include}" && sha256sum -c "$lab/headers.sha256")
cc=(cc -std=c11 -O2 -Wall -Wextra -Werror -I"$MODULE_INCLUDE" -fsanitize=address,undefined -fno-sanitize-recover=all)
"${cc[@]}" -fPIC -shared -fvisibility=hidden "$lab/decoder.c" -o "$tmp/decoder.so"
"${cc[@]}" "$lab/host.c" -ldl -o "$tmp/host"
"$tmp/host" "$tmp/decoder.so"
if [[ ${1:-} == --orbis ]]; then
  kodi=$(git -C "$MODULE_INCLUDE" rev-parse --show-toplevel)
  [[ $(realpath "$MODULE_INCLUDE") == "$kodi/xbmc/addons/kodi-dev-kit/include" ]]
  python3 -m scripts.ports audit-kodi "$kodi" "$(git -C "$kodi" rev-parse HEAD)"
  out=$(realpath -m "$2")
  bash "${KIT:?}/samples/module-check/build.sh" "$out" "$lab/decoder.c" libFarbfeld \
    ADDON_Create ADDON_GetTypeVersion ADDON_GetTypeMinVersion
  python3 - "$lab" "$out" <<'PY'
from pathlib import Path
import sys
import zipfile
lab, out = map(Path, sys.argv[1:])
with zipfile.ZipFile(out / "imagedecoder.farbfeld-0.1.0.zip", "x") as archive:
    for file in (lab / "addon.xml", lab / "LICENSE.txt", out / "libFarbfeld.prx"):
        entry = zipfile.ZipInfo("imagedecoder.farbfeld/" + file.name)
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, file.read_bytes())
PY
  python3 -m scripts.catalog piers-22 "$out/imagedecoder.farbfeld-0.1.0.zip"
fi
