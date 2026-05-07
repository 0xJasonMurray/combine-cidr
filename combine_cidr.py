#!/usr/bin/env python3
import argparse
import ipaddress
import sys


def parse_args():
    parser = argparse.ArgumentParser(description="Combine and summarize CIDR blocks")
    parser.add_argument("-f", "--file", help="Input file (default: stdin)")
    parser.add_argument("-w", "--write", help="Output file (default: stdout)")
    return parser.parse_args()


def read_cidrs(source):
    networks = []
    for line in source:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            networks.append(ipaddress.ip_network(line, strict=False))
        except ValueError as e:
            print(f"Warning: skipping invalid entry '{line}': {e}", file=sys.stderr)
    return networks


def main():
    args = parse_args()

    if args.file:
        with open(args.file) as f:
            networks = read_cidrs(f)
    else:
        networks = read_cidrs(sys.stdin)

    combined = list(ipaddress.collapse_addresses(networks))

    output = "\n".join(str(n) for n in combined) + ("\n" if combined else "")

    if args.write:
        with open(args.write, "w") as f:
            f.write(output)
    else:
        sys.stdout.write(output)


if __name__ == "__main__":
    main()
