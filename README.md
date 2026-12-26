# qq-daddy-stems

Persistent asset repository skeleton for **stem separation worker packages and stem runtime bundles** split out of `Qing-Audio/QQ-Daddy`.

- **Cadence:** Persistent (`v1.0.0`, rare updates).
- **Consumer:** [`qq-daddy-slim`](../qq-daddy-slim) pins exact filenames, sizes, and SHA-256 digests in `manifest/components.json`.
- **Policy:** Never commit binary `.pkg`/`.zip` archives or `pkgpart-*` chunks to git. Publish them as versioned GitHub Release assets and validate with `scripts/verify_manifest.py`.

## Contents (Release Assets & CN-Mirror Policy)

| Component ID | Platform | Archive | Size | SHA-256 Known | Release Status |
| --- | --- | --- | ---: | --- | --- |
| `worker-arm64` | `macos-arm64` | `QQ-Daddy-Stems-1.0.0-arm64-worker-7f8346b2234529ec.pkg` | 0.07 MiB | Yes | Published in `v1.0.0` (no CN mirror) |
| `worker-x86_64` | `macos-x86_64` | `QQ-Daddy-Stems-1.0.0-x86_64-worker-7f8346b2234529ec.pkg` | 0.07 MiB | Yes | Published in `v1.0.0` (no CN mirror) |
| `runtime-arm64` | `macos-arm64` | `QQ-Daddy-Stems-1.0.0-arm64-runtime-c2185a7f26c8f258.pkg` | 148.08 MiB | Yes | Deferred (superseded by CN PyPI managed venv; 10 parts in `QQ-Daddy` draft) |
| `runtime-x86_64` | `macos-x86_64` | `QQ-Daddy-Stems-1.0.0-x86_64-runtime-e7431870305a6d6e.pkg` | 227.70 MiB | Yes | Deferred (superseded by CN PyPI managed venv; 15 parts in `QQ-Daddy` draft) |
| `engine-win-x64` | `windows-x64` | `qqd-engine-e325158cdf953e50f83e.zip` | 284.37 MiB | Yes | Deferred (superseded by CN PyPI managed venv) |

## Note on Managed Python Venvs

Users on macOS/Windows with `uv` or CPython 3.11 can skip downloading the large `runtime-*` / `engine` bundles by running `qq-daddy-slim/scripts/bootstrap-env.sh stems` and setting `QQ_DADDY_STEM_PYTHON`.

## Verify Local Assets

```bash
python3 scripts/verify_manifest.py --dir /path/to/downloaded/stems
```
