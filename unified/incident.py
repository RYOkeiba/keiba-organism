"""Minimal append-only emergency path; deliberately independent of application imports."""
import datetime as dt
import json
import os
import sys
import hashlib
from pathlib import Path


def record(path, stage, code, *, race=None):
    if path.is_symlink():
        raise ValueError("Incident ledger must not be a symlink")
    path.parent.mkdir(parents=True,exist_ok=True)
    value={"stage":stage,"type":code,"captured_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
           "run_id":os.getenv("GITHUB_RUN_ID","local"),"attempt":os.getenv("GITHUB_RUN_ATTEMPT","1")}
    if race is not None:
        value.update({k:race[k] for k in ("domain","venue_code","race_id","scheduled_start_utc")})
    serial=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    value["sha256"]=hashlib.sha256(serial(value).encode()).hexdigest()
    needs_newline=False
    if path.is_file() and path.stat().st_size:
        with path.open("rb") as f:
            f.seek(-1,2)
            needs_newline=f.read(1)!=b"\n"
    with path.open("ab") as f:
        f.write((("\n" if needs_newline else "")+serial(value)+"\n").encode())
        f.flush()
        os.fsync(f.fileno())


if __name__=="__main__":
    record(Path(sys.argv[1]),sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "workflow_failure")
