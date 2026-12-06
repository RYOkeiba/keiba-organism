"""Prevent a sealed paper record from reaching push near or after its off time."""
import datetime as dt
import json
import subprocess
from . import core as c


def git(*args):
    return subprocess.check_output(["git",*args])


def main():
    changed=git("diff","--name-only","-z","HEAD^","HEAD").decode().split("\0")
    for path in changed:
        if path!="unified/ledger/g_entry_decisions.jsonl" and (
                not path.startswith("unified/data/") or not path.endswith((
                    "/paper_tickets.jsonl","/learning_forecasts.jsonl","/market_locks.jsonl"))):
            continue
        old=subprocess.run(["git","show","HEAD^:"+path],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        before=old.stdout if old.returncode==0 else b""
        after=git("show","HEAD:"+path)
        if not after.startswith(before):
            raise ValueError("Unexpected paper-lock rewrite at publish")
        for line in after[len(before):].splitlines():
            data=c.verify(json.loads(line))
            start=c.stamp(data["scheduled_start_utc"])
            if c.now()>=start-dt.timedelta(seconds=15):
                raise ValueError("Paper-lock publication is too near or past the off")
            if c.stamp(data["captured_utc"])>=start:
                raise ValueError("Invalid post-start paper lock")


if __name__=="__main__":
    main()
