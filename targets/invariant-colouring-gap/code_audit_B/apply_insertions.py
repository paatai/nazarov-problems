# Curated by Paata Ivanisvili
"""Put the blocks of insertions.tex (and optionally of a second file that replaces blocks) into a copy of main.tex.
usage: python3 apply_insertions.py main.tex out.tex insertions.tex [replacement.tex]
"""
import re
import sys


def blocks(fn):
    out, cur = {}, None
    for line in open(fn):
        m = re.match(r"%%%% BLOCK (\w+) \|", line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "".join(v).strip("\n") + "\n" for k, v in out.items()}


src, dst = sys.argv[1:3]
B = {}
for fn in sys.argv[3:]:
    B.update(blocks(fn))
t = open(src).read()


def once(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:80])
    t = t.replace(old, new)


used = set()


def b(k):
    used.add(k)
    return B[k]


a = "but for which every periodic proper colouring uses at least $K$ colours.\n\\end{theorem}\n"
once(a, a + "\n" + b("1a"))
a = "\\section{Non-amenable groups and graphs with finitely many orbits}\\label{s:orbits}\n"
once(a, b("1b") + "\n" + a)
i = t.index("\\item[(4)] \\emph{Periodic colourings of Cayley graphs.}")
j = t.index("\\item[(5)]", i)
t = t[:i] + b("1c") + t[j:]
a = "\\subsection{Conventions}\n"
once(a, b("2a") + "\n" + a)
a = "\\section{Open questions}\\label{s:open}\n"
once(a, b("2b") + "\n" + a)
a = "\\bibitem{Ti}\n"
once(a, b("2c") + "\n" + a)
if "1d" in B:
    a = "\\bibitem{LN}\n"
    once(a, b("1d") + "\n" + a)
assert used == set(B), set(B) - used
open(dst, "w").write(t)
print("written", dst, "blocks", sorted(used))
