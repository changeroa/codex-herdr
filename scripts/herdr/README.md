# Local Herdr sessions

Run the official standalone Codex CLI in local Herdr panes. Install it using the [standalone installer](../../README.md#installing-and-running-codex-cli) and keep its normal launcher, `~/.local/bin/codex`, on the shell PATH.

## Migrating a Mac from the custom build

1. Verify that `~/.local/bin/codex --version` works. Remove the marked `HERDR VERIFIED CODEX CLIENT` block from `~/.zshrc` so new Herdr shells use the normal PATH.
2. For callers using the old `~/.local/share/herdr-codex/current/bin/codex` path, install the adjacent `codex` script in a new compatibility release's `bin/` directory. Link `native` to `~/.codex/packages/standalone/current` and point helper binaries and resources at that distribution. Switch the old package's `current` symlink to the compatibility release once validated. Existing release directories can be kept for rollback.
3. Open a new pane and run `command -v codex` and `codex --version`. To switch a running conversation, exit Codex and run `~/.local/bin/codex resume <session-id>` in the same pane. The Herdr server can stay running.

The compatibility entry point follows the official installer's active release on each invocation. Run its argument and exit-status check with `python3 scripts/herdr/test_launch.py`.
