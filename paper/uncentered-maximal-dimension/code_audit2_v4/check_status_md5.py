"""Audit 2 (version 4): compare the md5 sums listed in the 'Version 4' section of STATUS.md with the files in code/,
count the files, check that every file is below 1 MB, and compare rerun outputs with the stored outputs after masking
timing stamps.  Usage: python3 check_status_md5.py [rerun_dir]"""
import hashlib
import os
import re
import sys

PAPER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(PAPER, "code")


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


status = open(os.path.join(PAPER, "STATUS.md"), encoding="utf-8").read()
v4 = status.split("## Version 3: FINAL")[0]
rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{32})` \|", v4, re.M)
print(f"STATUS.md version-4 rows with an md5: {len(rows)}")
bad = 0
for name, want in rows:
    path = os.path.join(CODE, name)
    if not os.path.exists(path):
        print(f"  MISSING {name}")
        bad += 1
        continue
    got = md5(path)
    flag = "ok" if got == want else "MISMATCH"
    bad += got != want
    print(f"  {flag:8s} {name:36s} {os.path.getsize(path):7d} bytes  {got}")
print(f"mismatches or missing: {bad}")

files = sorted(os.listdir(CODE))
sizes = {f: os.path.getsize(os.path.join(CODE, f)) for f in files}
big = max(sizes, key=sizes.get)
print(f"files in code/: {len(files)}; largest {big} ({sizes[big]} bytes); files >= 1 MB: "
      f"{[f for f, s in sizes.items() if s >= 10**6]}")
print(f"__pycache__ present: {'__pycache__' in files}")

for f in ("chain_2d_out.txt", "lemma_D3_markov_out.txt", "cube_coverage_out.txt"):
    print(f"stored {f}: md5 {md5(os.path.join(CODE, f))}, size {sizes[f]}")

main_tex = os.path.join(PAPER, "main.tex")
main_pdf = os.path.join(PAPER, "main.pdf")
print(f"main.tex md5 {md5(main_tex)}; main.pdf md5 {md5(main_pdf)} ({os.path.getsize(main_pdf)} bytes)")


def masked(path):
    out = []
    for line in open(path, encoding="utf-8").read().splitlines():
        if re.match(r"^(real|user|sys)\t", line) or not line.strip():
            continue
        out.append(re.sub(r"\[\d+s\]|\(\d+s\)|total time \d+s", "<T>", line))
    return out


if len(sys.argv) > 1:
    rerun = sys.argv[1]
    pairs = {"check_scalar_steps.py": "check_scalar_steps.txt", "check_D2_1d.py": "check_D2_1d_out.txt",
             "check_r4_slab.py": "check_r4_slab.txt", "check_chain_1d.py": "check_chain_1d.txt",
             "lemma_D3_markov.py": "lemma_D3_markov_out.txt", "chain_2d.py": "chain_2d_out.txt",
             "cube_coverage.py": "cube_coverage_out.txt"}
    for script, stored in pairs.items():
        new = os.path.join(rerun, f"out_{script}.txt")
        same_bytes = md5(new) == md5(os.path.join(CODE, stored))
        same_masked = masked(new) == masked(os.path.join(CODE, stored))
        print(f"rerun {script:22s} byte-identical: {same_bytes!s:5s}  identical after masking timings: {same_masked}")
