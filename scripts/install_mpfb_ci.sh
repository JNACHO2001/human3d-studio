#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Use a disposable CI environment}"
revision=80919fa4682335c41847f761a4d79dcad4124732
source_dir="$RUNNER_TEMP/mpfb-source"
git init "$source_dir"
git -C "$source_dir" remote add origin https://github.com/makehumancommunity/mpfb2.git
git -C "$source_dir" fetch --depth 1 origin "$revision"
git -C "$source_dir" checkout --detach FETCH_HEAD
test "$(git -C "$source_dir" rev-parse HEAD)" = "$revision"
test -f "$source_dir/src/mpfb/data/3dobjs/base.obj"
test -f "$source_dir/src/mpfb/data/targets/macrodetails/macro.json"
blender --command extension build --source-dir "$source_dir/src/mpfb" --output-dir "$RUNNER_TEMP"
blender --command extension install-file --repo user_default --enable "$RUNNER_TEMP/mpfb-2.0.17.zip"
blender --background --python-exit-code 1 --python scripts/blender_smoke.py
