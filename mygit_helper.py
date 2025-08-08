#!/usr/bin/env python3
"""
mygit_helper: helper functions for mygit

author:
    - name: <Jin Liu>
    - email: <z5596858@ad.unsw.edu.au>
    - date: <25/07/2025>

version:
    - 0.4
    - 09/08/2025
"""

import hashlib
import os
from pathlib import Path
import re
import sys


# common files & directories
# CUR_DIR = Path("__file__").resolve().parent
CUR_DIR = Path(".") 
MYGIT_DIR = CUR_DIR / ".mygit"  # .mygit directory
# .mygit directory
STAGE_DIR = MYGIT_DIR / "STAGED"  # Staging area
REPO_DIR = MYGIT_DIR / "REPO"  # Repository
COMMIT_HASH = MYGIT_DIR / "commit_hash"  # Commit file line: filename, commit_hash
STAGE_HASH = MYGIT_DIR / "stage_hash"  # Index file line: filename, staged_hash
COMMIT_HISTORY = MYGIT_DIR / "commit_history"  # Commit history
INDEX = MYGIT_DIR / "index"  # Index file

# regex for valid filenames
FILENAME_REGEX = r"^[a-zA-Z0-9][a-zA-Z0-9_.-]*$"

# track all file status globally
file_status = {}


# check argument count
# def check_args_count(info: str, count: int = 1):
#     if len(sys.argv) != count:
#         print(info, file=sys.stderr)
#         sys.exit(1)

# print error message
def print_error(info: str) -> None:
    print(info, file=sys.stderr)
    sys.exit(1)

# check if .mygit directory exists
def check_mygit_dir(cmd: str) -> None:
    if not Path(".mygit").exists():
        print_error(f"{cmd}: error: mygit repository directory .mygit not found")

# hash a file
def hash_file(file_path: Path) -> str:
    hasher = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

# get all legal local files
def get_local_files() -> list[str]:
    file_names = []
    for file in CUR_DIR.glob("*"):
        if file.is_file() and re.search(FILENAME_REGEX, file.name):
            file_names.append(file.name)
    file_names.sort()
    return file_names

# read index
# def read_index() -> dict[str, list[str, str]]:
#     if not INDEX_HASH.exists():
#         return {}
#     with open(INDEX_HASH, "r") as f:
#         return {line.strip().split()[0]: line.strip().split()[1:] for line in f.readlines()}

# get indexed files
def get_indexed_files() -> set[str]:
    with open(INDEX, "r") as f:
        return {line.strip() for line in f.readlines()}

# write indexed files
def write_indexed_files(indexed_files: set[str]) -> None:
    with open(INDEX, "w") as f:
        for file in indexed_files:
            f.write(f"{file}\n")

# get staged file hashes
def get_staged_file_hashes() -> dict[str, str]:
    with open(STAGE_HASH, "r") as f:
        return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get staged files
def get_staged_files() -> list[str]:
    with open(STAGE_HASH, "r") as f:
        return [line.strip().split()[0] for line in f.readlines()]

# get committed file hashes
def get_committed_file_hashes() -> dict[str, str]:
    with open(COMMIT_HASH, "r") as f:
        return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get committed files
def get_committed_files() -> list[str]:
    with open(COMMIT_HASH, "r") as f:
        return [line.strip().split()[0] for line in f.readlines()]

# get file status
# def get_file_status(file: str) -> str:
#     index = read_index()
#     if file not in index:
#         return "untracked"
#     if 
#     if index[file][0] != hash_file(Path(file)):
#         return "unstaged"
#     return "staged"

# test
def main():
    print(f"hash: {hash_file(Path('mygit_helper.py'))}")
    print(f"index: {read_index()}")


if __name__ == "__main__":
    main()
