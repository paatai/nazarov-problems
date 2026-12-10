"""Helpers for run_checks.sh (written for the paper).  Each subcommand prints one summary line per item and exits
non-zero on any mismatch.  Run from the copied code/ directory (layout code_A/, code_hostile_A/, code_blind_A/).

  cnf_A s n mode               main encoding (code_A/sat_model.py dimacs): md5 of the CNF against code_A/cert_log.txt
  cnf_B kind s n ref [opts]    blind encoding (code_blind_A/enc.py): md5 of the CNF against the md5 ref
  cases_B kind s n list ref    blind case split (enc.py --chars, then cases.py): base CNF md5 against ref, and every
                               case md5 against the list 'list' (e.g. b77_md5.txt) in code_blind_A/results_cases.txt
  counts                       every calibration record lists exactly n pieces and n isometries
  r6_cnf                       blind tiling CNFs of the straight and zigzag heptiamonds, L = 7..42, against the
                               md5s recorded in code_blind_A/results_cases.txt
  corner_B                     blind corner test (iamonds.py) for the 24 heptiamonds, r <= 7, without writing to /tmp/blindA
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="cnf-", dir=os.environ.get("RERUN_TMP", "/tmp"))


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def header(path):
    with open(path) as f:
        for line in f:
            if line.startswith("p cnf"):
                return line.strip()
    return "?"


def cnf_A(s, n, mode):
    d = os.path.join(HERE, "code_A")
    out = os.path.join(TMP, "A_%s_s%s_n%s.cnf" % (mode, s, n))
    subprocess.run([sys.executable, "sat_model.py", "dimacs", s, n, mode, out], cwd=d, check=True,
                   stdout=subprocess.DEVNULL)
    m, h = md5(out), header(out)
    os.remove(out)
    ref = None
    for line in open(os.path.join(d, "cert_log.txt")):
        if re.search(r" %s\(s=%s,n=%s\):" % (mode, s, n), line):
            ref = re.search(r"cnf md5 ([0-9a-f]+)", line).group(1)
            break
    ok = (m == ref)
    print("main encoding %s(s=%s,n=%s): [%s] md5 %s %s" % (mode, s, n, h, m, "MATCH" if ok else "MISMATCH (ref %s)" % ref))
    return ok


def cnf_B(kind, s, n, ref, *opts):
    d = os.path.join(HERE, "code_blind_A")
    out = os.path.join(TMP, "B_%s_%s_%s.cnf" % (kind, s, n))
    subprocess.run([sys.executable, "enc.py", kind, s, n, "--out", out] + list(opts), cwd=d, check=True,
                   stdout=subprocess.DEVNULL)
    m, h = md5(out), header(out)
    os.remove(out)
    os.remove(out + ".meta.json")
    ok = (m == ref)
    print("blind encoding %s(%s,%s) %s: [%s] md5 %s %s" % (kind, s, n, " ".join(opts) or "(v2)", h, m,
                                                          "MATCH" if ok else "MISMATCH (ref %s)" % ref))
    return ok


def recorded_list(name):
    rows, on = {}, False
    for line in open(os.path.join(HERE, "code_blind_A", "results_cases.txt")):
        if line.startswith("## md5 list "):
            on = line.split()[3].rstrip(":") == name
            continue
        if line.startswith("##"):
            on = False
        if on and line.strip():
            a, _, m = line.split()
            rows[int(a)] = m
    return rows


def cases_B(kind, s, n, name, baseref):
    d = os.path.join(HERE, "code_blind_A")
    base = os.path.join(TMP, "base_%s_%s_%s.cnf" % (kind, s, n))
    subprocess.run([sys.executable, "enc.py", kind, s, n, "--out", base, "--chars"], cwd=d, check=True,
                   stdout=subprocess.DEVNULL)
    bm, bh = md5(base), header(base)
    out = subprocess.run([sys.executable, "cases.py", base, os.path.join(TMP, "case")], cwd=d, check=True,
                         capture_output=True, text=True).stdout
    got = {}
    for line in out.splitlines():
        a, path, m = line.split()
        got[int(a)] = m
        os.remove(path)
    os.remove(base)
    os.remove(base + ".meta.json")
    ref = recorded_list(name)
    ok = (got == ref) and (bm == baseref)
    agree = sum(1 for a in ref if got.get(a) == ref[a])
    print("blind case split %s(%s,%s) --chars: base [%s] md5 %s %s; %d cases generated, %d of %d recorded case md5s "
          "(%s) match: %s" % (kind, s, n, bh, bm, "MATCH" if bm == baseref else "MISMATCH (ref %s)" % baseref,
                              len(got), agree, len(ref), name, "MATCH" if ok else "MISMATCH"))
    return ok


def counts():
    ok = True
    for p in sorted(glob.glob(os.path.join(HERE, "code_A", "sol_*.json"))):
        r = json.load(open(p))
        good = len(r["pieces"]) == r["n"] == len(r["isometries"])
        ok &= good
        print("%s: n=%d pieces=%d isometries=%d %s" % (os.path.basename(p), r["n"], len(r["pieces"]),
                                                      len(r["isometries"]), "OK" if good else "BAD"))
    for p in sorted(glob.glob(os.path.join(HERE, "code_blind_A", "sols", "*.json"))):
        r = json.load(open(p))
        good = len(r["pieces"]) == r["n"] == len(r["isos"])
        ok &= good
        print("sols/%s: n=%d pieces=%d isometries=%d %s" % (os.path.basename(p), r["n"], len(r["pieces"]),
                                                           len(r["isos"]), "OK" if good else "BAD"))
    return ok


def r6_cnf():
    sys.path.insert(0, os.path.join(HERE, "code_blind_A"))
    import iamonds as I
    ref = {}
    for line in open(os.path.join(HERE, "code_blind_A", "results_cases.txt")):
        m = re.match(r"(hept\d+_L\d+\.cnf) ([0-9a-f]{32}) ", line)
        if m:
            ref[m.group(1)] = m.group(2)
    shapes = I.free_iamonds(7)
    ok = True
    for idx in (0, 9):
        for L in range(7, 43, 7):
            name = "hept%d_L%d.cnf" % (idx, L)
            path = os.path.join(TMP, name)
            npl, nv, nc, m = I.tiling_cnf(shapes[idx], L, path)
            os.remove(path)
            os.remove(path + ".pl.json")
            good = (m == ref.get(name))
            ok &= good
            print("%s: %d copies, %d vars, %d clauses, md5 %s %s" % (name, npl, nv, nc, m, "MATCH" if good else "MISMATCH"))
    return ok


def corner_B():
    sys.path.insert(0, os.path.join(HERE, "code_blind_A"))
    import iamonds as I
    shapes = I.free_iamonds(7)
    fails = {}
    for idx, sh in enumerate(shapes):
        first = None
        for r in range(1, 8):
            if not I.corner_test(sh, r):
                first = r
                break
        fails[idx] = first
    survivors = [i for i, f in fails.items() if f is None]
    hist = {}
    for f in fails.values():
        if f is not None:
            hist[f] = hist.get(f, 0) + 1
    print("free heptiamonds: %d; corner test fails for %d (first failing r: %s); survivors for r <= 7: %s" % (
        len(shapes), len(shapes) - len(survivors), dict(sorted(hist.items())), survivors))
    return len(shapes) == 24 and survivors == [0, 9]


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    ok = globals()[cmd](*args)
    sys.exit(0 if ok else 1)
