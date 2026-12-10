#!/usr/bin/env python3
"""Solve a DIMACS file with CaDiCaL (DRAT proof in /tmp), check UNSAT with drat-trim, log results.

usage: run.py CNF [--solve-timeout S] [--check-timeout S] [--log FILE]
SAT models are saved as CNF.model (list of true variables) for decoding by decode.py.
"""
import sys, os, time, subprocess, hashlib, json, argparse

CADICAL = "/tmp/cadical/build/cadical"
DRATTRIM = "/tmp/drat-trim/drat-trim"
LRATCHECK = "/tmp/blindA/lrat-check"  # gcc -O2 -o /tmp/blindA/lrat-check /tmp/drat-trim/lrat-check.c


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cnf")
    ap.add_argument("--solve-timeout", type=int, default=1200)
    ap.add_argument("--check-timeout", type=int, default=1800)
    ap.add_argument("--log", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.jsonl"))
    ap.add_argument("--no-proof", action="store_true")
    ap.add_argument("--lrat", action="store_true", help="write a text LRAT proof and check it with lrat-check")
    a = ap.parse_args()
    cnf = a.cnf
    rec = dict(cnf=os.path.basename(cnf), md5=md5(cnf))
    proof = cnf + (".lrat" if a.lrat else ".drat")
    # CaDiCaL 3.1 omits some variables from the printed witness unless --modelalllits=true
    cmd = ["timeout", str(a.solve_timeout), "nice", "-n", "10", CADICAL, "-q", "--modelalllits=true"]
    if a.lrat:
        cmd += ["--lrat=true", "--binary=false"]
        rec["proof_format"] = "LRAT"
    cmd.append(cnf)
    if not a.no_proof:
        cmd.append(proof)
    t = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    rec["solve_time_s"] = round(time.time() - t, 2)
    rec["solver_exit"] = p.returncode
    if p.returncode == 10:
        rec["result"] = "SAT"
        model = []
        for line in p.stdout.splitlines():
            if line.startswith("v "):
                model += [int(x) for x in line[2:].split() if int(x) > 0]
        tset = set(model)
        violated = 0
        with open(cnf) as f:
            for line in f:
                if line.startswith(("p", "c")):
                    continue
                lits = [int(x) for x in line.split()[:-1]]
                if not any((l > 0 and l in tset) or (l < 0 and -l not in tset) for l in lits):
                    violated += 1
        rec["model_violated_clauses"] = violated
        with open(cnf + ".model", "w") as f:
            json.dump(model, f)
    elif p.returncode == 20:
        rec["result"] = "UNSAT"
    else:
        rec["result"] = "UNKNOWN (timeout %ds)" % a.solve_timeout
    if os.path.exists(proof):
        rec["proof_bytes"] = os.path.getsize(proof)
        if rec["result"] == "UNSAT" and a.lrat:
            t = time.time()
            q = subprocess.run(["timeout", str(a.check_timeout), "nice", "-n", "10", LRATCHECK, cnf, proof],
                               capture_output=True, text=True)
            rec["check_time_s"] = round(time.time() - t, 2)
            out = q.stdout + q.stderr
            rec["lrat_check"] = "VERIFIED" if "c VERIFIED" in out and "NOT VERIFIED" not in out else "NOT VERIFIED"
        elif rec["result"] == "UNSAT":
            t = time.time()
            q = subprocess.run(["timeout", str(a.check_timeout + 60), "nice", "-n", "10", DRATTRIM, cnf, proof,
                                "-t", str(a.check_timeout)], capture_output=True, text=True)
            rec["check_time_s"] = round(time.time() - t, 2)
            out = q.stdout + q.stderr
            rec["drat_trim"] = "VERIFIED" if "s VERIFIED" in out else "NOT VERIFIED"
            rec["drat_trim_tail"] = [l for l in out.splitlines() if l.startswith("s ") or "TIMEOUT" in l][-3:]
        os.remove(proof)
    print(json.dumps(rec))
    with open(a.log, "a") as f:
        f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
