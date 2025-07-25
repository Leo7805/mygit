import sys

# check argument count
def check_arg_count(info: str, count: int = 1):
    if len(sys.argv) != count:
        print(info, file=sys.stderr)
        sys.exit(1)

# test
def main():
    check_arg_count()

if __name__ == "__main__":
    main()
