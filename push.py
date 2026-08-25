#!/usr/bin/env python3
"""Stage, commit, and push changes in this repo to GitHub Pages.

One-shot:
    python push.py                 # commit + push now, auto message
    python push.py "your message"  # commit + push now, custom message

Watch mode (auto-push on every save):
    python push.py --watch                  # checks every 5s
    python push.py --watch --interval 10     # custom poll interval
"""

import argparse
import subprocess
import sys
import time
from datetime import datetime
from typing import Optional


def run(cmd: list[str], check: bool = True) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 and check:
        print(result.stdout.strip())
        print(result.stderr.strip(), file=sys.stderr)
        sys.exit(result.returncode)
    return result.stdout.strip()


def git_status() -> str:
    return run(["git", "status", "--porcelain"])


def commit_and_push(message: Optional[str] = None) -> bool:
    status = git_status()
    if not status:
        return False

    final_message = message or f"Update {datetime.now():%Y-%m-%d %H:%M}"
    run(["git", "add", "-A"])
    run(["git", "commit", "-m", final_message])
    run(["git", "push"])
    print(f"[{datetime.now():%H:%M:%S}] Pushed: {final_message}")
    return True


def watch(interval: int, debounce: int = 3) -> None:
    print(f"Watching for changes (checking every {interval}s). Ctrl+C to stop.")
    while True:
        try:
            if git_status():
                # wait for the file to stop changing before committing
                time.sleep(debounce)
                if git_status():
                    commit_and_push()
            time.sleep(interval)
        except KeyboardInterrupt:
            print("\nStopped watching.")
            break


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("message", nargs="?", help="commit message")
    parser.add_argument("--watch", action="store_true", help="watch and auto-push on change")
    parser.add_argument("--interval", type=int, default=5, help="poll interval in seconds (watch mode)")
    args = parser.parse_args()

    if args.watch:
        watch(args.interval)
        return

    if not commit_and_push(args.message):
        print("Nothing to commit — working tree is clean.")


if __name__ == "__main__":
    main()
