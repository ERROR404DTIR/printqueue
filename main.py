#!/usr/bin/env python3
"""Inspect local CUPS queues through lpstat without changing print jobs."""
import argparse, json, shutil, subprocess, sys

def run_lpstat(args):
    if not shutil.which("lpstat"): raise RuntimeError("lpstat not found; install the CUPS client tools")
    proc=subprocess.run(["lpstat",*args],text=True,capture_output=True,timeout=10)
    if proc.returncode: raise RuntimeError(proc.stderr.strip() or f"lpstat exited {proc.returncode}")
    return proc.stdout.splitlines()

def parse_printers(lines):
    rows=[]
    for line in lines:
        parts=line.split()
        if len(parts)>=2 and parts[0] in {"printer","device"}:
            rows.append({"name":parts[1],"status":" ".join(parts[2:])})
    return rows

def parse_jobs(lines):
    jobs=[]
    for line in lines:
        parts=line.split()
        if len(parts)>=3:
            jobs.append({"queue":parts[0],"job_id":parts[1],"owner":parts[2],"details":" ".join(parts[3:])})
    return jobs

def collect():
    return {"printers":parse_printers(run_lpstat(["-p"])),
            "jobs":parse_jobs(run_lpstat(["-o"]))}

def self_test():
    p=parse_printers(["printer Office is idle. enabled since today","printer Lab disabled"])
    j=parse_jobs(["Office-17 alice 1024 Tue 11:00","Lab-18 bob 2048 Tue 11:02"])
    assert len(p)==2 and p[0]["name"]=="Office"
    assert j[1]["job_id"]=="Lab-18" and j[0]["owner"]=="alice"
    print("Self-test passed.")

def main():
    p=argparse.ArgumentParser(description="Read-only local CUPS status")
    p.add_argument("--json",action="store_true"); p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    if a.self_test: self_test(); return 0
    try: data=collect()
    except (RuntimeError,subprocess.TimeoutExpired) as e: print(f"printqueue: {e}",file=sys.stderr); return 2
    if a.json: print(json.dumps(data,indent=2))
    else:
        print("Printers")
        for x in data["printers"]: print(f'  {x["name"]}: {x["status"]}')
        print("\nQueued jobs")
        for x in data["jobs"]: print(f'  {x["job_id"]} · {x["queue"]} · {x["owner"]} · {x["details"]}')
        if not data["jobs"]: print("  No queued jobs.")
    return 0
if __name__=="__main__": raise SystemExit(main())
