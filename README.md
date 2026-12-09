# MyGit

A small, educational version control system implemented in Python. It models a
working directory, a staging area, and numbered commits using local files in
`.mygit/`.

## Requirements

- Python 3.9 or newer (uses built-in generic type annotations).
- No third-party dependencies.

Run each command with `python3` followed by its script path. Commands operate on
the **current working directory**, so use a separate directory for experiments.

## Commands

| Command | Purpose |
| --- | --- |
| `mygit-init` | Initialize `.mygit/`. |
| `mygit-add filenames...` | Stage files or record deletion of indexed files. |
| `mygit-commit [-a] -m message` | Commit staged changes; `-a` first updates already indexed files. |
| `mygit-log` | Display commit IDs and messages, newest first. |
| `mygit-show [commit]:filename` | Display a committed file, or the staged file when the commit is omitted. |
| `mygit-status` | Compare working files, the index, and the latest commit. |
| `mygit-rm [--force] [--cached] filenames...` | Remove files; `--cached` keeps working copies and `--force` bypasses safety checks. |
| `mygit-branch [-d] [branch-name]` | Intended to list, create, or delete branch names; implementation is incomplete. |

Commit IDs start at `0`. Filenames must start with an ASCII letter or digit and
contain only ASCII letters, digits, underscores, periods, or hyphens. Nested paths
are not supported. This project's `.gitignore` applies to Git; MyGit does not
implement ignore rules.

## Example workflow

The following shows the intended workflow. **It currently stops at `mygit-init`**
because initialization does not create the branch directory. See the limitations
below; the example is provided as a usage reference until that defect is fixed.

From the directory containing these scripts, run:

```sh
MYGIT_SCRIPTS="$PWD"
MYGIT_DEMO_DIR="$(mktemp -d)"
cd "$MYGIT_DEMO_DIR"

python3 "$MYGIT_SCRIPTS/mygit-init"
printf 'hello\n' > example.txt
python3 "$MYGIT_SCRIPTS/mygit-add" example.txt
python3 "$MYGIT_SCRIPTS/mygit-commit" -m "First commit"
python3 "$MYGIT_SCRIPTS/mygit-log"
python3 "$MYGIT_SCRIPTS/mygit-show" 0:example.txt
python3 "$MYGIT_SCRIPTS/mygit-show" :example.txt
python3 "$MYGIT_SCRIPTS/mygit-rm" --cached example.txt
```

## Project layout

- `mygit-*`: command-line entry points.
- `mygit_helper.py`: storage paths, hashing, staging, snapshots, status, and branch helpers.
- `.mygit/`: local runtime data, ignored by Git.
- `.mygit2/` and `oth/`: local experiments; not required to run the commands.

## Current limitations

This is a work in progress, not a replacement for Git:

- Fresh initialization fails because the branch directory is missing.
- `mygit-status` refers to an undefined `CUR_DIR` variable.
- Branch operations are incomplete: listing without arguments accesses a missing
  argument, and the branch storage helpers are not defined.
- `mygit-show` expects a colon-delimited argument; malformed input can produce a traceback.
- Some historical `.mygit2/` data is already tracked by Git. Ignore rules do not
  untrack existing files; the cleanup preserves that data and existing changes.

Use disposable directories when experimenting. There is no automated test suite
in the repository.
