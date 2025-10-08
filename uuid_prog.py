#!/usr/bin/env python3
import argparse
import uuid
import sys

def generate_uuid(version: int) -> str:
    if version == 1:
        return str(uuid.uuid1())
    elif version == 4:
        return str(uuid.uuid4())
    else:
        print(f"Unsupported UUID version: {version}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Generate UUIDs from the command line."
    )
    parser.add_argument(
        "-c", "--count",
        type=int,
        default=1,
        help="Number of UUIDs to generate (default: 1)"
    )
    parser.add_argument(
        "-v", "--version",
        type=int,
        choices=[1, 4],
        default=4,
        help="UUID version to generate (default: 4)"
    )

    args = parser.parse_args()

    for _ in range(args.count):
        print(generate_uuid(args.version))

if __name__ == "__main__":
    main()