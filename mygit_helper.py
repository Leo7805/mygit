#!/usr/bin/env python3
"""
mygit_helper: helper functions for mygit

author:
    - name: <Jin Liu>
    - email: <z5596858@ad.unsw.edu.au>
    - date: <25/07/2025>

version:
    - 1.0
    - 11/08/2025
"""

from email import message
import hashlib
import re
import shutil
import sys
from pathlib import Path


# Global files & directories
FILENAME_REGEX = r"^[a-zA-Z0-9][a-zA-Z0-9_.-]*$" # regex for valid filenames

MYGIT_DIR = Path(".mygit")  # mygit repository directory
BRANCHES_FILE = MYGIT_DIR / "branches"  # Branches file, each line: <branch_name>
MAIN_BRANCH = "trunk" # main branch name
CURRENT_BRANCH = MAIN_BRANCH
BRANCH_DIR = MYGIT_DIR / CURRENT_BRANCH  # default branch directory
INDEX_INFO = BRANCH_DIR / "index_info"  # Index file, each line: <indexed filename> <hash value>
STAGE_DIR = BRANCH_DIR / "STAGED"  # Staging area directory
COMMIT_INFO = BRANCH_DIR / "commit_info"  # Commit information file, each line: <commit_file> <hash value> <commit_id>
COMMIT_HISTORY = BRANCH_DIR / "commit_history"  # Commit history file, each line: <commit_id> <commit_message>
REPO_DIR = BRANCH_DIR / "REPO"  # Repository directory

# set up mygit directory structure
def setUp(cmd: str) -> None:
    check_mygit_dir(cmd)    # check if .mygit directory exists

    global CURRENT_BRANCH, BRANCH_DIR, INDEX_INFO, STAGE_DIRCOMMIT_INFO, COMMIT_HISTORY, REPO_DIR

    # get current branch name
    with open(BRANCHES_FILE, "r") as f:
        for line in f:
            if line.startswith('@'):
                CURRENT_BRANCH = line.strip()[1:]
                break

    # update branch directory
    BRANCH_DIR = MYGIT_DIR / CURRENT_BRANCH
    INDEX_INFO = BRANCH_DIR / "index_info"  # Index file, each line: <indexed filename> <hash value>
    STAGE_DIR = BRANCH_DIR / "STAGED"  # Staging area directory
    COMMIT_INFO = BRANCH_DIR / "commit_info"  # Commit information file, each line: <commit_file> <hash value> <commit_id>
    COMMIT_HISTORY = BRANCH_DIR / "commit_history"  # Commit history file, each line: <commit_id> <commit_message>
    REPO_DIR = BRANCH_DIR / "REPO"  # Repository directory

# mygit-init, create a git repo
def create_repo() -> None:
    # create a ".mygit" directory
    MYGIT_DIR.mkdir()
    STAGE_DIR.mkdir()  # Staging area
    REPO_DIR.mkdir()  # Repository
    INDEX_INFO.touch()  # index file info
    COMMIT_INFO.touch()  # commit file info
    COMMIT_HISTORY.touch()  # commit history

    with open(BRANCHES_FILE, "w") as f:
        f.write('@' + MAIN_BRANCH) # start with '@', means current branch

    print("Initialized empty mygit repository in .mygit")

# get current branch
def get_current_branch() -> str:
    with open(BRANCHES_FILE, "r") as f:
        return f.readline().strip()


# print error message and exit
def print_error(info: str) -> None:
    print(info, file=sys.stderr)
    sys.exit(1)

# check if .mygit directory exists
def check_mygit_dir(cmd: str) -> None:
    if not MYGIT_DIR.exists():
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

# get committed files info: filename filehash
def get_commit_info() -> dict[str, list[str, str]]:
    with open(COMMIT_INFO, "r") as f:
        return {line.strip().split()[0]: [line.strip().split()[1], line.strip().split()[2]] for line in f.readlines()}

# get commit hashes
def get_commit_hashes() -> dict[str, str]:
    with open(COMMIT_INFO, "r") as f:
        return {line.strip().split()[0]: line.strip().split()[1] for line in f.readlines()}

# get committed filenames
def get_commits() -> list[str]:
    with open(COMMIT_INFO, "r") as f:
        return [line.strip().split()[0] for line in f.readlines()]

# write committed files info: filename filehash
def write_commit_info(commit_info: dict[str, list[str, str]]) -> None:
    with open(COMMIT_INFO, "w") as f:
        for file, (hash, commit_id) in commit_info.items():
            f.write(f"{file} {hash} {commit_id}\n")


# git-add all indexed files
def add_to_index(files: list[str]) -> None:
    index_info = get_index_info()

    for file in files:

        # remove deleted files from index
        if not Path(file).exists():
            del index_info[file]
            Path(STAGE_DIR / file).unlink(missing_ok=True)  # remove file from staging area
            continue

        # update new file and modified file
        file_hash = hash_file(Path(file))
        if file not in index_info or index_info[file] != file_hash:
            shutil.copy(file, STAGE_DIR / file)  # copy to staging area
            index_info[file] = file_hash

    write_index_info(index_info)  # write indexed files

# get current commit id
def get_commit_id() -> int:
    commit_id = 0
    for dir in REPO_DIR.glob("commit_*"):
        if dir.is_dir():
            commit_id += 1
    return commit_id

# update repo info and commit changes
def update_repo(commit_id: int) -> None:
    # create commit directory for current commit
    commit_dir = REPO_DIR / f"commit_{commit_id}"
    commit_dir.mkdir(parents=True, exist_ok=True)

    commits = get_commits() # get commited file lists
    commit_info = get_commit_info()  # get committed file info
    index_info = get_index_info()  # get indexed file info
    commit_dir = REPO_DIR / f"commit_{commit_id}"

    # remove deleted files
    for file in commits:
        if file not in index_info:  # if the file is not indexed
            del commit_info[file]  # remove file from commit info

    # update repo info & copy files
    for file in index_info:
        # update new file and modified file
        if file not in commits or index_info[file] != commit_info[file][0]:  # if the file is not committed yet
            commit_info[file] = [index_info[file], str(commit_id)]  # add file to commit info
            shutil.copy(STAGE_DIR / file, commit_dir / file)  # copy file to commit directory

    write_commit_info(commit_info)  # write commit info to commit_info file

# write current commit info to a snapshot file
def write_snapshot(commit_id: int) -> None:
    snapshot_file = REPO_DIR / f"snapshot_{commit_id}"
    commit_info = get_commit_info()
    with open(snapshot_file, "w") as f:
        for file, (hash, file_commit_id) in commit_info.items():
            f.write(f"{file} {file_commit_id}\n")

# write the commit message to the commit history file
def write_commit_history(commit_id: int, message: str) -> None:
    with open(COMMIT_HISTORY, "r+") as f:
        content = f.read()
        f.seek(0)
        f.write(f"{commit_id} {message}\n")
        f.write(content)
    print(f"Committed as commit {commit_id}")

# read committed IDs
def read_commit_IDs() -> list[str]:
    with open(COMMIT_HISTORY, "r") as f:
        return [line.strip().split()[0] for line in f.readlines()]

# get snapshot info
def read_snapshot_info(commit_id: str) -> dict[str, str]:
    snapshot_file = REPO_DIR / f"snapshot_{commit_id}"
    if not snapshot_file.exists():
        return {}
    with open(snapshot_file, "r") as f:
        return dict(line.strip().split() for line in f.readlines())

# check if file exists in commit n
def check_commit_file(commit_id: str, file_name: str) -> bool:
    snapshot_info = read_snapshot_info(commit_id)
    return file_name in snapshot_info   

# show file contents
def show_file_contents(file_name: str, commit_id: str) -> None:
    # show index file
    if not commit_id:
        show_index_file(file_name)
        return
    # show file in commit n
    snapshot_info = read_snapshot_info(commit_id)
    file_commit_id = snapshot_info.get(file_name, None)
    if file_commit_id is None:
        print_error(f"Fatal error!")
    with open(REPO_DIR / f"commit_{file_commit_id}" / file_name, "r") as f:
        print(f.read(), end='')

# show index file contents
def show_index_file(file_name: str) -> None:
    staged_file = STAGE_DIR / file_name
    with open(staged_file, "r") as f:
        print(f.read(), end='')

# check if arguments is a option
def is_option(arg: str) -> bool:
    return arg.startswith("-") and len(arg) > 1

# check if the file is in the index
def is_file_indexed(file_name: str) -> bool:
    indices = get_indices()
    return file_name in indices

# check remove safety for "mygit-rm --cached"
def check_remove_cached_safety(file_name: str, script_name: str) -> None:
    index_hashes = get_index_info()
    commit_hashes = get_commit_hashes()

    if not Path(file_name).exists():
        return

    file_hash = hash_file(file_name)
    index_hash = index_hashes.get(file_name)
    commit_hash = commit_hashes.get(file_name)

    if file_hash != index_hash and index_hash != commit_hash:
        print_error(f"{script_name}: error: '{file_name}' in index is different to both the working file and the repository")

# check remove safety for "mygit-rm"
def check_remove_safety(file_name: str, script_name: str) -> None:
    index_hashes = get_index_info()
    commit_hashes = get_commit_hashes()

    # if file does not exist, it's safe to delete
    if not Path(file_name).exists():    
        return
    
    file_hash = hash_file(file_name)
    index_hash = index_hashes.get(file_name)
    commit_hash = commit_hashes.get(file_name)

    if file_hash != index_hash:
        if index_hash != commit_hash:
            print_error(f"{script_name}: error: '{file_name}' in index is different to both the working file and the repository")
        else: # git-commit the indexed file
            print_error(f"{script_name}: error: '{file_name}' in the repository is different to the working file")
    else: # git-add changes, haven't committed yet
        if index_hash != commit_hash:
            print_error(f"{script_name}: error: '{file_name}' has staged changes in the index")

# remove files from index
def remove_indexed_files(file_names: list[str]) -> None:
    index_hashes = get_index_info()
    for file_name in file_names:
        if file_name in index_hashes:
            del index_hashes[file_name]  # remove file from index
            Path(STAGE_DIR / file_name).unlink(missing_ok=True)  # remove file from staging area
    write_index_info(index_hashes)  # write updated index info

# remove files from stage area
def remove_cached_files(file_names: list[str]) -> None:
    remove_indexed_files(file_names)  # remove files from index

# remove files from working area
def remove_working_files(file_names: list[str]) -> None:
    for file_name in file_names:
        Path(file_name).unlink(missing_ok=True)  # remove file from working directory

# remove files from working area and indexed area
def remove_files(file_names: list[str]) -> None:
    remove_cached_files(file_names)  # remove files from index
    remove_working_files(file_names)  # remove files from working area

# get status of files
def get_file_status() -> dict[str, str]:
    status = {}
    index_hashes = get_index_info()
    commit_hashes = get_commit_hashes()
    
    local_files = get_local_files()   # read files in current directory

    # status for deleted indexed files
    for file in commit_hashes:
        if file not in index_hashes:
            if file in local_files:
                status[file] = "deleted from index"
            else:
                status[file] = "file deleted, deleted from index"

    # status for deleted local files
    for file in index_hashes:
        if file not in local_files:
            index_hash = index_hashes[file]
            commit_hash = commit_hashes.get(file)

            if file not in commit_hashes: # haven't been committed yet
                status[file] = "added to index, file deleted"
            elif index_hash == commit_hash: # commit the delete change
                status[file] = "file deleted"
            else:   # file has been committed once, changes staged, but now deleted
                status[file] = "file deleted, changes staged for commit"

    # status for local files
    for file in local_files:
        # file that is not in index
        if file not in index_hashes and file not in commit_hashes:  # file is not indexed and not committed
            status[file] = "untracked"
            continue

        file_hash = hash_file(file)
        index_hash = index_hashes.get(file)
        commit_hash = commit_hashes.get(file)

        # indexed file that has no working changes and no staged changes
        if file_hash == index_hash == commit_hash:
            status[file] = "same as repo"
            continue

        if file not in commit_hashes:   # haven't been committed yet
            if file_hash == index_hash:
                status[file] = "added to index" # indexed, not changed, not committed
            else:
                status[file] = "added to index, file changed"   # indexed, changed, not committed
        elif index_hash:   # now commit, file has been committed once
            if index_hash == commit_hash:
                if file_hash != index_hash: # changed not staged
                    status[file] = "file changed, changes not staged for commit"
            elif file_hash == index_hash:   # git-add new change, need to commit
                status[file] = "file changed, changes staged for commit"
            elif file_hash != index_hash:
                status[file] = "file changed, different changes staged for commit"

    return status

# delete branch
def delete_branch(branch_name: str) -> None:
    branches = get_branches()
    if branch_name not in branches:
        print_error(f"Branch '{branch_name}' does not exist.")
        return
    branches.remove(branch_name)
    write_branches(branches)
    print(f"Deleted branch '{branch_name}'.")

# create branch
def create_branch(branch_name: str) -> None:
    branches = get_branches()
    if branch_name in branches:
        print_error(f"Branch '{branch_name}' already exists.")
        return
    branches.append(branch_name)
    write_branches(branches)
    print(f"Created branch '{branch_name}'.")

# list branches
def list_branches() -> None:
    branches = get_branches()
    if not branches:
        print("No branches found.")
        return
    print("Current branches:")
    for branch in branches:
        print(f" - {branch}")