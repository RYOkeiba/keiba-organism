"""Prove that both staged and rebased publications preserve existing ledger bytes."""
import argparse
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args])


def check(*, committed=False):
    diff = ("HEAD^", "HEAD") if committed else ("--cached",)
    before, after = ("HEAD^:", "HEAD:") if committed else ("HEAD:", ":")
    for name in git("diff", *diff, "--name-only", "-z").decode().split("\0"):
        if not name.startswith("unified/") or not name.endswith(".jsonl"):
            continue
        old = subprocess.run(
            ["git", "show", before + name], stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        new = git("show", after + name)
        if old.returncode == 0 and not new.startswith(old.stdout):
            raise SystemExit(f"Refusing to rewrite existing ledger: {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--committed", action="store_true")
    check(committed=parser.parse_args().committed)
