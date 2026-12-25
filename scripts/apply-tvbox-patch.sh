#!/bin/bash
# Patches the installed lime so Android builds also run on OpenGL ES 2.0 GPUs.
# Run from the repository root, after installing dependencies with hmm.
set -e
PATCH="$PWD/patches/lime-tvbox-gles2.patch"
cd "$(haxelib libpath lime)"
if git apply --reverse --check "$PATCH" 2>/dev/null; then
  echo "Patch already applied."
else
  git apply "$PATCH"
  echo "Patch applied. Now run: haxelib run lime rebuild android"
fi
