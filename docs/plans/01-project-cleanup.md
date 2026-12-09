# Project cleanup

## Approved scope

- [x] Add a README describing requirements, commands, usage, and limitations.
- [x] Extend ignore rules for Python, macOS, and local repository data.
- [x] Normalize ignore-file permissions while preserving existing work and data.
- [x] Verify syntax, command behavior in temporary directories, and the final diff.

Source behavior changes and large refactors are outside this batch.

## Validation

- Python 3.13.3: AST syntax checks passed for all nine Python source files.
- All seven non-init commands correctly rejected an absent repository.
- A temporary repository with manually supplied storage directories passed add,
  staged and historical show, commit, log, unchanged commit, commit -a,
  rm --cached, and rm checks.
- Fresh init, status, and branch listing reproduced existing failures documented
  in the README; these source defects remain outside the approved cleanup scope.
- Ignore matching passed for macOS metadata, bytecode, both virtual environment
  paths, local MyGit repositories, and scratch files.
- git diff --check passed.
- Existing source edits, tracked data, and deleted files were preserved.
