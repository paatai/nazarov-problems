import hashlib, subprocess

old_tex = subprocess.run(
    ["git", "show", "48f0bdeb:paper/reflectionless-products/main.tex"],
    cwd="/workspace", capture_output=True, check=True).stdout.decode("utf-8")
new_tex = subprocess.run(
    ["git", "show", "9c18cb4b:paper/reflectionless-products/main.tex"],
    cwd="/workspace", capture_output=True, check=True).stdout.decode("utf-8")

fixes = [
    ("R1a",
     r"and, for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,",
     r"and, \onepass\ for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,"),
    ("R1b",
     r"So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided}, Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete} and Proposition~\ref{prop:edgewall} were checked by the audit only,",
     r"So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided} except the converse bound in (b), Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete}, Proposition~\ref{prop:edgewall} and the converse bound in Proposition~\ref{prop:onesided}(b) were checked by the audit only,"),
    ("A2 (other auditor, sec. 1.9)",
     r"Whether \eqref{eq:H1} can fail near a point of $A'$ for a non-periodic $k$-reflectionless measure is open (\S\ref{subsec:problems}).",
     r"By Theorem~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact}, \eqref{eq:H1} can fail only near a finite end of the support that lies in $A'$; whether it can fail there is open (\S\ref{subsec:problems})."),
]

t = old_tex
print("v13 md5", hashlib.md5(old_tex.encode()).hexdigest())
for name, old, new in fixes:
    print(name, "old count in v13:", old_tex.count(old), "| new count in rev1:", new_tex.count(new),
          "| old count in rev1:", new_tex.count(old))
    assert t.count(old) == 1
    t = t.replace(old, new)
print("reconstructed md5", hashlib.md5(t.encode()).hexdigest())
print("rev1 md5         ", hashlib.md5(new_tex.encode()).hexdigest())
print("identical:", t == new_tex)
