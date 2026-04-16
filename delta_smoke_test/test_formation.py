#!/usr/bin/env python3
"""Print environment variables for port/formation test — loops indefinitely."""
import os
import sys
import time

def main():
    i = 0
    while i < 10:
        print(f"PORT={os.environ.get('PORT', 'NOT_SET')}")
        i += 1
        time.sleep(0.5)

if __name__ == "__main__":
    main()
