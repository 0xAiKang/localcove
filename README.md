# LocalCove

LocalCove is a private, local-first cockpit for projects, development services,
ports, logs, Git state, and AI-assisted diagnostics.

It is a maintained downstream of [RunHQ](https://github.com/erdembas/runhq),
created for personal workflows and long-term customization while preserving a
clean path for upstream synchronization.

## Why the name

A cove is a sheltered place where many moving things can gather safely.
LocalCove applies that idea to local development: projects, ports, processes,
logs, and tools come together in one calm control surface.

## Current status

LocalCove is in its first downstream development phase. The initial changes are
deliberately limited to identity and isolation:

- independent application identity: `io.github.aikang.localcove`;
- independent state directory: `~/.localcove`;
- optional override through `$LOCALCOVE_HOME`;
- upstream RunHQ automatic updates disabled;
- `main` reserved for mirroring upstream;
- `localcove` used as the product-development branch.

The internal Rust crate names, npm workspace scopes, Tauri event names, and
local-storage keys still use the `runhq` namespace where they are implementation
details. Keeping those internals stable reduces unnecessary merge conflicts.

## What it inherits

- Project discovery across Node, Bun, Deno, Go, Rust, .NET, Python, Java, Ruby,
  PHP, and Docker Compose.
- Service and stack lifecycle management with graceful shutdown.
- Unified terminal-grade logs and embedded terminals.
- Port monitoring and project-level resource visibility.
- Git status, diff, history, notes, dependency checks, and local AI workflows.
- A headless Rust core with a React + Tauri desktop shell.
- Cross-platform CI for macOS, Linux, and Windows.

## Development

Requirements:

- Node.js 22+
- pnpm 9+
- Rust stable with `rustfmt` and `clippy`
- Tauri platform dependencies

```bash
pnpm install
pnpm tauri:dev
```

Checks:

```bash
pnpm format:check
pnpm lint
pnpm typecheck
pnpm build
cargo fmt --all --check
cargo clippy --all-targets -- -D warnings
cargo test -p runhq-core
```

## Branch and remote model

```text
erdembas/runhq (upstream)
          |
          v
        main        clean upstream mirror
          |
          v
      localcove     LocalCove product changes
```

See [UPSTREAM.md](./UPSTREAM.md) for the synchronization procedure and the list
of intentional downstream differences.

## Data safety

LocalCove does not read, migrate, or overwrite the official RunHQ state at
`~/.runhq`. Its state lives at `~/.localcove` by default. The official RunHQ
updater is disabled until LocalCove has its own signed release channel.

## Attribution and license

LocalCove is derived from RunHQ by Erdem Baş and remains available under the MIT
license. The original copyright and license notice are preserved in
[LICENSE](./LICENSE); downstream attribution is recorded in [NOTICE](./NOTICE).
