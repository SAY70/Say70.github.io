#!/usr/bin/env python3
"""Stage, commit, and push all changes in this repo to GitHub Pages.

Usage:
    python push.py                 # commit with an auto-generated message
    python push.py "your message"  # commit with a custom message
"""

import subprocess
import sys
from datetime import datetime


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout.strip())
    if result.returncode != 0:
        print(result.stderr.strip(), file=sys.stderr)
        sys.exit(result.returncode)
    return result.stdout.strip()


def main():
    status = run(["git", "status", "--porcelain"])
    if not status:
        print("Nothing to commit — working tree is clean.")
        return

    print("Changes to be pushed:")
    print(status)

    message = sys.argv[1] if len(sys.argv) > 1 else f"Update {datetime.now():%Y-%m-%d %H:%M}"

    run(["git", "add", "-A"])
    run(["git", "commit", "-m", message])
    run(["git", "push"])
    print("Pushed to GitHub.")


if __name__ == "__main__":
    main()
