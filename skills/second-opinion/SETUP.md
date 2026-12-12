# Setting up the second opinion (one time, by hand)

Until these steps are done, `/second-opinion` and the two optional steps in the issue workflow that
call the same script print a one-line skip and nothing is sent. Run the steps with
`/walk-me-through` if you want them one at a time.

Why an API key and not a Google subscription: Google's FAQ says using its coding tool from
third-party software such as Claude Code breaks the consumer terms and recommends an API key, and
on a paid API project Google does not use prompts or responses to improve its products.
Sources: https://antigravity.google/docs/faq , https://aistudio.google.com/docs/terms

## Steps

1. **A dedicated project with billing.** In Google AI Studio (https://aistudio.google.com), create
   a new project used for nothing else, and enable billing on it. Billing is what makes it a paid
   project; the free tier's content is used for training.
2. **A spending cap.** Set a monthly limit on that project. If only a Cloud Billing *budget* is
   offered, know that a budget alerts and does not stop spending. The hard stop is
   `monthly_budget_usd` in `~/.claude/registry/second-vendor.toml` (10 dollars as shipped), which the
   script enforces from its own log.
3. **An API key** in that project, restricted to the Gemini API.
4. **The CLI is installed** (done 2026-11-30): release v0.5.0 at `~/.local/bin/gemini-api`, checksum
   verified. To update later, download the Linux x86_64 archive and `checksums.txt` from
   https://github.com/google-gemini/gemini-api-cli/releases , verify, and replace the binary.
5. **Store the key, in your own terminal, not in a Claude session:** run `gemini-api configure`
   and paste the key into the form. It goes to the OS keychain when one is available, otherwise to
   `~/.config/gemini-api/config.yaml`; if it landed in that file, run
   `chmod 600 ~/.config/gemini-api/config.yaml`. Check with `gemini-api whoami`. Do not put the key
   in `.bashrc`, in `settings.json`, in any project file, or in a chat.
6. **Flags and exit codes were checked** against v0.5.0 (done 2026-12-01): `generate` accepts
   `--stdin`, `--system <text>`, `-m`, `--stream=false`, `--output-format json`, `--timeout` and
   `--body` (which carries the thinking level and `store: false`), and exit 3 means authentication.
   After an update, re-check with `gemini-api generate --help`; the places to change are
   `build_argv()`, `read_reply()` and `CLI_EXIT_AUTH` in `~/.claude/scripts/second_opinion.py`.
7. **Proof, one command:**
   `python3 -B /home/reese/.claude/scripts/second_opinion.py doctor --live`
   Expected: `second-opinion: READY (gemini-4-neon, <t>s, about $0.0001)` and one line in
   `~/.claude/logs/second-opinion.jsonl`.

## If auto mode blocks the send

A session in auto mode may stop and ask before sending project content to an outside service. That
is the safety check working: approve that one call. A standing line in `~/.claude/settings.json`
that approves the script would cover every later call from any session, typed by you or not, which
is wider than "each send is approved when it happens". Add one only if you decide you want that;
only you edit that file, and an assistant never proposes the edit to get past a block.

## Models and thinking

Three models are on the allowed list in `~/.claude/registry/second-vendor.toml`:

| Model | Price per million tokens (in / out) | Use | Measured 2026-12-01 |
|---|---|---|---|
| `gemini-4-neon` (default) | $3 / $15 | everyday reviews | a review at `high`: about 45 cents, 4 minutes |
| `gemini-4-carbon` | $4 / $20 | the hardest plans; slowest | at `high`: 67 cents and no answer; a plan at `medium`: 4 cents, 40 seconds |
| `gemini-4-hydrogen` | $1.50 / $7.50 | small, routine checks | a review at `high`: 14 cents, 90 seconds |

Thinking is billed at the output price and is most of the cost. Choose per call with `--model` and
`--thinking`; the defaults are Neon at `high`. Carbon takes `low`, `medium` or `high`: use `medium`.

**Keep billing active while hydrogen is on the list.** Hydrogen also has a free tier. If billing on
the key's project lapsed, a hydrogen call would still go through, on the free tier, where Google uses
the content for training. Neon and carbon have no free tier and simply fail.

Every request is sent with `store: false`, so Google does not keep it as a stored interaction.

## What the script will and will not attach

A file inside a project marked `allow`, or a scratch file from a session started in the project the
call is filed under. Nothing from another project's scratch folder, nothing under `~/.claude/plans`,
`projects`, `archive` or `agent-memory`, no `.env`, key or database file. There is no flag that
changes the registry, the limits or the log.

## Turning a project on or off

Edit its entry in `~/.claude/registry/projects.toml` (`second_vendor = "allow"` or `"deny"`), then
run `python3 -B /home/reese/.claude/scripts/registry.py check`. Client lanes and the LLC folder stay
`deny`; a `restricted` project cannot be set to `allow`.

## Undo

Delete the API key in AI Studio, then remove the local copy with `gemini-api auth logout` (the key
may be in the system keychain, so deleting the config file is not enough), and unset
`GEMINI_API_KEY` if your shell sets it. With no key left, every call exits with the "no key" skip
and nothing is sent. To stop sends at once without touching the key, set the project to `deny`.
