# Upstream synchronization

LocalCove is a downstream project derived from
[erdembas/runhq](https://github.com/erdembas/runhq) under the MIT license.

## Repository model

- `upstream` points to `erdembas/runhq`.
- `origin` points to `0xAiKang/localcove`.
- `main` is reserved as a clean mirror of `upstream/main`.
- `localcove` contains LocalCove-specific product changes.

Do not commit LocalCove features directly to `main`.

## Sync procedure

```bash
git fetch upstream --tags
git switch main
git merge --ff-only upstream/main
git push origin main

git switch localcove
git merge main
```

Prefer syncing reviewed upstream releases or fixes over merging every automated
dependency update immediately. After a merge, run the full frontend and Rust
checks before pushing the product branch.

## Intentional downstream differences

- Product identity: LocalCove / `io.github.aikang.localcove`.
- State directory: `~/.localcove` or `$LOCALCOVE_HOME`.
- The official RunHQ updater is disabled. LocalCove will not consume binaries
  signed or distributed by the upstream project.
- Internal crate names, package scopes, event names, and storage keys retain the
  `runhq` namespace where they are implementation details. This keeps the diff
  smaller and reduces future upstream merge conflicts.

Initial downstream base: upstream commit `877263faa569e7914b5c96ae0d153500b0fdd0b7`.
