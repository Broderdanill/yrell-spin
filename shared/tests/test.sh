#!/usr/bin/env bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P)" || exit 1
for f in "$ROOT"/*.sh "$ROOT"/26.*/*.sh "$ROOT"/26.*/tools/*.sh;do [[ ! -e "$f" ]] || bash -n "$f" || exit 1;done
python3 "$ROOT/shared/tests/test_definitions.py" || exit 1
for sdk in 26.2.01 26.3.01;do python3 "$ROOT/$sdk/tools/redact-log.py" --self-test || exit 1;done
TSC="$(command -v tsc)"; if [[ -z "$TSC" ]];then for t in "$ROOT"/26.*/.sdk-build/*/library/lib/bundle/src/main/webapp/node_modules/.bin/tsc;do [[ ! -x "$t" ]] || { TSC="$t";break; };done;fi
[[ -n "$TSC" ]] || { echo 'TypeScript compiler missing; install tsc or build with SDK first';exit 1; }
TMP="$(mktemp -d)" || exit 1;trap 'rm -rf -- "$TMP"' EXIT
mkdir -p "$TMP/src/view-components/yrell-spin" "$TMP/src/shared"
cp -a "$ROOT/shared/ui/." "$TMP/src/view-components/yrell-spin/";cp -a "$ROOT/shared/core/." "$TMP/src/shared/"
mapfile -d '' sources < <(find "$TMP/src" -name '*.ts' -print0)
"$TSC" --strict --target ES2022 --module commonjs --lib ES2022,DOM --experimentalDecorators --rootDir "$TMP/src" --outDir "$TMP/out" "$ROOT/shared/tests/sdk-shape-stubs.d.ts" "${sources[@]}" || exit 1
node "$ROOT/shared/tests/core.test.cjs" "$TMP/out" || exit 1
node "$ROOT/shared/tests/runtime.test.cjs" "$TMP/out" || exit 1
echo 'Offline tests PASS (SDK shape stubs; no real SDK compilation or deployment)'
