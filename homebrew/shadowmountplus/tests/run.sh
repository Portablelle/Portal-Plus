#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
${CC:-cc} -std=gnu11 -Wall -Wextra -Werror -pthread -Itests/stubs -Ibuild/include \
  tests/test_title_dir.c build/src/sm_shellcore_bridge.S -o build/test-title-dir
./build/test-title-dir

${CC:-cc} -std=c11 -Wall -Wextra -Werror -Ibuild/include tests/test_botty_storage_policy.c -o build/test-storage-policy
./build/test-storage-policy
${CC:-cc} -std=gnu11 -Wall -Wextra -Werror -Itests/stubs -Ibuild/include tests/test_storage_copy.c -o build/test-storage-copy
./build/test-storage-copy
${CC:-cc} -std=c11 -Wall -Wextra -Werror -Ibuild/include tests/test_image_rebase.c -o build/test-image-rebase
./build/test-image-rebase

python3 tests/test_storage_admission.py
python3 tests/test_storage_capacity.py

# Upstream's own configuration regressions (format v2, reloads, watches), built
# against the vendored host json-c that build.sh prepared.
JSON_C_CFLAGS="-I$PWD/build/.deps/json-c-host-sanitize/include" \
JSON_C_LIBS="$PWD/build/.deps/json-c-host-sanitize/lib/libjson-c.a -lm" \
  python3 build/tools/test_runtime_config.py --sanitize

python3 tests/test_fakelib_cache.py
