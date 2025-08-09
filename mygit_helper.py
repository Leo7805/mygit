#!/usr/bin/env python3
"""
mygit_helper: helper functions for mygit

author:
    - name: <Jin Liu>
    - email: <z5596858@ad.unsw.edu.au>
    - date: <25/07/2025>

version:
    - 0.6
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
INDEX_INFO = MYGIT_DIR / "index_info"  # Index file, each line: <indexed filename> <hash value>
STAGE_DIR = MYGIT_DIR / "STAGED"  # Staging area directory
COMMIT_INFO = MYGIT_DIR / "commit_info"  # Commit information file, each line: <commit_id> <commit_message>
COMMIT_HISTORY = MYGIT_DIR / "commit_history"  # Commit history file, each line: <commit_id> <commit_message>
REPO_DIR = MYGIT_DIR / "REPO"  # Repository directory
# STAGE_HASH = MYGIT_DIR / "stage_hash"  # staged files hashes, each line: <staged filename> <hash value>
# COMMIT_HASH = MYGIT_DIR / "commit_hash"  # committed files hashes, each line: <committed filename> <hash value>
# INDEX = MYGIT_DIR / "index"  # Index file, each line: <indexed filename>
# INDEX = MYGIT_DIR / "index"  # Index file, each line: <indexed filename> <hash value>

# regex for valid filenames
FILENAME_REGEX = r"^[a-zA-Z0-9][a-zA-Z0-9_.-]*$"

# track all file status globally
# file_status = {}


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

# check if filename is valid
def is_valid_filename(filename: str) -> bool:
    return re.search(FILENAME_REGEX, filename) is not None

# get all legal local files
def get_local_files() -> list[str]:
    file_names = []
    for file in CUR_DIR.glob("*"):
        if file.is_file() and is_valid_filename(file.name):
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
# def get_indexed_files() -> set[str]:
#     with open(INDEX, "r") as f:
#         return {line.strip() for line in f.readlines()}
    
# read indexed files:  <filename> <hash value>
def get_index_info() -> dict[str, str]:
    with open(INDEX_INFO, "r") as f:
        return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get indexed filenames
def get_indices() -> set[str]:
    with open(INDEX_INFO, "r") as f:
        return {line.strip().split()[0] for line in f.readlines()}

# write indexed files: <filename> <hash value>
def write_index_info(indexed_files: dict[str, str]) -> None:
    with open(INDEX_INFO, "w") as f:
        for file, hash in indexed_files.items():
            f.write(f"{file} {hash}\n")

# write indexed files
# def write_indexed_files(indexed_files: set[str]) -> None:
#     with open(INDEX, "w") as f:
#         for file in indexed_files:
#             f.write(f"{file}\n")

# get staged file hashes
# def get_staged_file_hashes() -> dict[str, str]:
#     with open(STAGE_HASH, "r") as f:
#         return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get staged files
# def get_staged_files() -> list[str]:
#     with open(STAGE_HASH, "r") as f:
#         return [line.strip().split()[0] for line in f.readlines()]

# get committed file info: filename filehash
# def get_committed_file_hashes() -> dict[str, str]:
#     with open(COMMIT_HASH, "r") as f:
#         return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get committed files info: filename filehash
def get_commit_info() -> dict[str, str]:
    with open(COMMIT_INFO, "r") as f:
        return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get committed filenames
def get_commits() -> list[str]:
    with open(COMMIT_INFO, "r") as f:
        return [line.strip().split()[0] for line in f.readlines()]

# write committed files info: filename filehash
def write_commit_info(commit_info: dict[str, str]) -> None:
    with open(COMMIT_INFO, "w") as f:
        for file, hash in commit_info.items():
            f.write(f"{file} {hash}\n")

# get committed numbers
def get_commit_numbers() -> list[str]:
    with open(COMMIT_HISTORY, "r") as f:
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
# def main():
#     print(f"hash: {hash_file(Path('mygit_helper.py'))}")
#     print(f"index: {read_index()}")


# if __name__ == "__main__":
#     main()
