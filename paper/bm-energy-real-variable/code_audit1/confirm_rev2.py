"""Paper auditor 1, confirmation of revision 2: the main.tex of commit d053208e with the single replacement
'1866--1874.' -> '1841--1849.' must equal the current main.tex; build the current main.tex four times in /tmp and
compare its text with the working-tree main.pdf. Only reads the repository (git show is read-only)."""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))


def main():
    rev1 = subprocess.run(["git", "show", "d053208e:paper/bm-energy-real-variable/main.tex"], cwd=PAPER,
                          capture_output=True, text=True, check=True).stdout
    new = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
    old_s, new_s = "1866--1874.", "1841--1849."
    print(f"Old occurs {rev1.count(old_s)} time(s) in revision 1; New occurs {new.count(new_s)} time(s) in revision 2; "
          f"Old occurs {new.count(old_s)} time(s) in revision 2")
    print("revision 1 + one replacement == revision 2:", rev1.replace(old_s, new_s) == new)

    work = tempfile.mkdtemp(prefix="bm-audit1-rev2-")
    open(os.path.join(work, "main.tex"), "w", encoding="utf-8").write(new)
    for k in range(4):
        r = subprocess.run(["nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, capture_output=True, text=True, timeout=300)
        print(f"  pdflatex pass {k + 1}: rc={r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errs = len(re.findall(r"^! ", log, re.M))
    warns = len(re.findall(r"warning", log, re.I))
    over = len(re.findall(r"^Overfull", log, re.M))
    under = len(re.findall(r"^Underfull", log, re.M))
    undef = len(re.findall(r"undefined", log, re.I))
    pages = re.findall(r"Output written on main.pdf \((\d+) pages, (\d+) bytes", log)
    print(f"build in {work}: errors={errs} 'warning' in log={warns} overfull={over} underfull={under} "
          f"'undefined' in log={undef} output={pages}")
    built = subprocess.run(["pdftotext", "-layout", os.path.join(work, "main.pdf"), "-"], capture_output=True,
                           text=True).stdout
    stored = subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), "-"], capture_output=True,
                            text=True).stdout
    print("'??' in built PDF text:", "??" in built)
    print("'1841' in built [KK24] line:", any("Lobachevskii" in l and "1841" in l for l in built.splitlines()))
    print("built PDF text == working-tree PDF text:", built == stored)
    for f in (os.path.join(work, "main.pdf"), os.path.join(PAPER, "main.pdf")):
        info = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
        print("  " + f + ": " + "; ".join(l.split(None, 1)[0] + " " + l.split(":", 1)[1].strip()
                                          for l in info.splitlines() if l.split(":")[0] in ("Author", "Pages")))


if __name__ == "__main__":
    main()
