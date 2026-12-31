# Curated by Paata Ivanisvili
# Old and new texts of the fixes; every old text must occur exactly once in main.tex; then the paper is compiled with all new texts.
# Usage: python3 fixes.py <path of main.tex>
import subprocess, sys, re
F=[]
def fix(name,old,new): F.append((name,old,new))
fix("1a",r"$\vartheta_i=(8\nu_0)^{-i}\vartheta_0$ for $1\le i\le\nu_0$.",r"$\vartheta_i=(8\nu_0)^{-i}\vartheta_0$ for $1\le i\le2\nu_0$.")
fix("1b",r"For $0\le i\le\nu_0$ we join two of the intervals",r"For $0\le i\le2\nu_0$ we join two of the intervals")
fix("1c",r"Otherwise $1\le n(0)\le n(1)\le\dots\le n(\nu_0)\le\nu_0$. So there is an $i<\nu_0$ with $n(i)=n(i+1)$,",
r"Otherwise $1\le n(0)\le n(1)\le\dots\le n(2\nu_0)\le2\nu_0$; an interval that contains components of $S_f$ and of $T_f$ is counted twice. So there is an $i<2\nu_0$ with $n(i)=n(i+1)$,")
fix("2",r"$I$ is a finite union of open intervals with $\overline I\subset(z_0-R,z_0+R)$.",
r"$I$ is a finite union of open intervals whose closures are disjoint and contained in $(z_0-R,z_0+R)$.")
fix("3a",r"of linear functions of $\im z$ in the half-planes, and of harmonic functions whose boundary values are step functions.",
r"of constants, of multiples of $\im z$, and of harmonic functions whose boundary values are step functions or, more generally, continuous up to finitely many jumps.")
fix("3b",r"So we may replace the step functions by continuous functions that are not smaller,",r"So we may replace these boundary values by continuous functions that are not smaller,")
fix("4",r"if $\Sigma$ is an interval (\cite{AS}, \cite{SI}; for",r"if $\Sigma$ is an interval (\cite{AS}, \cite{Iv}, \cite{SI}; for")
fix("5",r"where the maximum is taken over the components in the classes $0,\dots,i$, and it is $0$ if there are none.",
r"where the maximum is taken over the components in the classes $0,\dots,i$; if there are none, then $N_i=\beta$.")
fix("6",r"The proof is the one of \cite[Theorem~1.3(c)]{SI}, with Theorem~\ref{t:main} in the place of the assumption there.",
r"The proof uses the lemmas from the proof of \cite[Theorem~1.3]{SI}, with Theorem~\ref{t:main} in the place of the assumption there; it is shorter, because $\Sigma$ is fixed.")
fix("7",r"then the components of $S$ and of $T$ that have distances $\ge\varrho$ from $K$ and contents $>\alpha c$ are contained in the union of at most $\nu_0$ intervals of length $18c$.",
r"then there are at most $\nu_0$ intervals of length $18c$ such that every component of $S$ or of $T$ that has a distance $\ge\varrho$ from $K$ and a content $>\alpha c$ is contained in one of them.")
if __name__=="__main__":
    src=open(sys.argv[1]).read(); s=src; ok=True
    for n,o,w in F:
        c=src.count(o); print(n,"occurs",c,"times, line",src[:src.find(o)].count("\n")+1); ok&=(c==1); s=s.replace(o,w)
    open("main.tex","w").write(s)
    for _ in range(3): r=subprocess.run(["pdflatex","-interaction=nonstopmode","main.tex"],capture_output=True,text=True,errors="replace")
    print("all old texts unique:",ok,"| exit",r.returncode,"|",re.findall(r"Output written.*",r.stdout),"| warnings:",[l for l in r.stdout.splitlines() if re.search(r"Warning|Overfull|undefined|^!",l)])
