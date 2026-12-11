import hashlib, sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
print("input md5", hashlib.md5(t.encode()).hexdigest())

fixes = [
    ("R1a",
     r"and, for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,",
     r"and, \onepass\ for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,"),
    ("R1b",
     r"So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided}, Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete} and Proposition~\ref{prop:edgewall} were checked by the audit only,",
     r"So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided} except the converse bound in (b), Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete}, Proposition~\ref{prop:edgewall} and the converse bound in Proposition~\ref{prop:onesided}(b) were checked by the audit only,"),
]
for name, old, new in fixes:
    n = t.count(old)
    print(name, "occurrences of old:", n)
    assert n == 1, name
    t = t.replace(old, new)
open(dst, "w", encoding="utf-8").write(t)
print("output md5", hashlib.md5(t.encode()).hexdigest())
