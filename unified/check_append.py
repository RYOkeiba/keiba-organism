"""Before push, prove staged unified ledgers never rewrite or remove bytes."""
import subprocess

def git(*args):
    return subprocess.check_output(["git",*args])

for name in git("diff","--cached","--name-only","-z").decode().split("\0"):
    if not name.startswith("unified/") or not name.endswith(".jsonl"):
        continue
    old=subprocess.run(["git","show","HEAD:"+name],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    new=git("show",":"+name)
    if old.returncode==0 and not new.startswith(old.stdout):
        raise SystemExit(f"Refusing to rewrite existing ledger: {name}")
