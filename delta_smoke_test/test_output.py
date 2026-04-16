#!/usr/bin/env python3
"""Print colored output for color preservation test."""
import argparse
import sys
import time

# ANSI color codes
COLORS = [
    "\033[91m",  # red
    "\033[92m",  # green
    "\033[93m",  # yellow
    "\033[94m",  # blue
    "\033[95m",  # magenta
    "\033[96m",  # cyan
]
RESET = "\033[0m"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--count", type=int, default=10)
    args = parser.parse_args()

    color = COLORS[hash(args.name) % len(COLORS)]
    for i in range(args.count):
        print(f"{color}[{args.name}] Line {i+1}: Colored output test{RESET}")
        sys.stdout.flush()
        time.sleep(0.05)

if __name__ == "__main__":
    main()
