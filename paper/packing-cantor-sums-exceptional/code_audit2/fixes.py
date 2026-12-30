# Curated by Paata Ivanisvili
# Replacements of paper audit 2 for paper/packing-cantor-sums-exceptional. Usage: python3 fixes.py OLD_main.tex NEW_main.tex
import hashlib,sys
t=orig=open(sys.argv[1]).read(); assert hashlib.md5(t.encode()).hexdigest()=='691eb3e314bbb581d44f1eb12f72661a'
F=[
('1a',r"There are $j_0$ and $C$ such that for all $j\ge j_0$, $m\ge1$ and $\rho\in(0,\frac12]$",
 r"There are $j_0$, which depends only on $a$ and $I$ and not on $\varrho$, and $C$ such that for all $j\ge j_0$, $m\ge1$ and $\rho\in(0,\frac12]$"),
('1b',r"Let $I$ be one of them, and let $j_0$ be large.",
 r"Let $I$ be one of them, and let $j_0$ be the number of Lemma~\ref{l:trans} for $I$; it does not depend on the measure that is chosen below."),
('2',r"and so $0<\cH^{\delta_K}(E_K)<\infty$ \cite{MU}. For $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair",
 r"and so $0<\cH^{\delta_K}(E_K)<\infty$ and $\cH^{\delta_K}(E_K\cap B(x,r))\le Cr^{\delta_K}$ for all $x$ and $r>0$ \cite{MU}. The map $\alpha\mapsto a^{1/\alpha}$ is bi-Lipschitz on $[\frac1{K+1},1]\supset E_K$. So for $0<a<\frac13$ and for $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair"),
('3',r"contains the countable dense set of all $b$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}.",
 r"contains all $b$ with $d_a+d_b<1$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}; they form a countable dense subset of $\{b:d_a+d_b<1\}$."),
('4',r"The remaining configurations have a total weight $e^{h(\rho)m}$ with $h(\rho)\to0$, and so",
 r"The remaining configurations have a total weight of at most $2^{(2+\alpha)h(\rho)m}$, where $h$ is the binary entropy and $h(\rho)\to0$ as $\rho\to0$, and so"),
('5',r"If $Z=\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge2^sT^{-1}\sum_i\nu(E_i)\ge2^sT^{-1}\nu(Z)$.",
 r"If $Z\subset\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge\sum_i\cP^s_0(E_i\cap Z)\ge2^sT^{-1}\sum_i\nu(E_i\cap Z)\ge2^sT^{-1}\nu(Z)$."),
('6',r"These are Borel sets, and we claim that $\varrho(\bigcup_\tau G_\tau)=1$.",
 r"These are Borel sets, because \eqref{e:sep} is a closed condition on $b$ for given $R$ and $n$, and $\alpha(b)$ is continuous. We claim that $\varrho(\bigcup_\tau G_\tau)=1$."),
]
for k,a,b in F:
    assert orig.count(a)==1 and t.count(a)==1,(k,orig.count(a)); print(k,'line',orig[:orig.index(a)].count('\n')+1); t=t.replace(a,b)
open(sys.argv[2],'w').write(t); print(len(F),'replacements')
