#!/usr/bin/env python3
"""
mygit_helper: helper functions for mygit

author:
    - name: <Jin Liu>
    - email: <z5596858@ad.unsw.edu.au>
    - date: <25/07/2025>

version:
    - 0.1.1
    - 25/07/2025
"""

import sys


# check argument count
def check_args_count(info: str, count: int = 1):
    if len(sys.argv) != count:
        print(info, file=sys.stderr)
        sys.exit(1)


# test
def main():
    check_args_count("usage: mygit-cmd")


if __name__ == "__main__":
    main()
