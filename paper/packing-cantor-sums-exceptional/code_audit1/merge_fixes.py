# Curated by Paata Ivanisvili
# Fixes of both paper audits for paper/packing-cantor-sums-exceptional. Usage: python3 merge_fixes.py AUDITED_main.tex FINAL_main.tex "DATE"
# Labels: A1-k = issue k of AUDIT_paper_1.md, A2-k = issue k of AUDIT_paper_2.md. Every old text occurs exactly once.
import hashlib, sys
t = orig = open(sys.argv[1], encoding='utf-8').read(); assert hashlib.md5(t.encode()).hexdigest() == '691eb3e314bbb581d44f1eb12f72661a'
F = [
('A1-1', r"We show that for $a,b<\frac13$ the set of all $\lam>0$", r"We show that for $a,b<\frac13$ with $s<1$ and $\log b/\log a$ irrational the set of all $\lam>0$"),
('A1-7', r"The question remains open for every explicitly given pair with $s<1$.", r"The question remains open for every pair with $s<1$ that is given by a formula."),
('A2-3', r"contains the countable dense set of all $b$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}.",
 r"contains all $b$ with $d_a+d_b<1$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}; they form a countable dense subset of $\{b:d_a+d_b<1\}$."),
('A1-2, A2-2', r"For $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair",
 r"Let $0<a<\frac13$. The map $\alpha\mapsto a^{1/\alpha}$ is bi-Lipschitz on $[\frac1{K+1},1]\supset E_K$, and sets of dimension $0$ are null sets of $\cH^{\delta_K}$. So by Theorem~\ref{t:b}, for $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair"),
('A1-4, A2-4', r"The remaining configurations have a total weight $e^{h(\rho)m}$ with $h(\rho)\to0$, and so",
 r"The remaining configurations have a total weight of at most $2^{(2+\alpha)h(\rho)m}$, where $h$ is the binary entropy and $h(\rho)\to0$ as $\rho\to0$, and so"),
('A2-5', r"If $Z=\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge2^sT^{-1}\sum_i\nu(E_i)\ge2^sT^{-1}\nu(Z)$.",
 r"If $Z\subset\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge\sum_i\cP^s_0(E_i\cap Z)\ge2^sT^{-1}\sum_i\nu(E_i\cap Z)\ge2^sT^{-1}\nu(Z)$."),
('A1-5', r"we divide $X+z'X'$ by $z'$.", r"we divide $X+z'X'$ by $z'$; the radius then changes by a factor from a compact subset of $(0,\infty)$."),
('A1-3, A2-1 (Lemma 6.3)', r"There are $j_0$ and $C$ such that for all $j\ge j_0$,", r"There are $j_0$, which depends only on $a$ and $I$ and not on $\varrho$, and $C$ such that for all $j\ge j_0$,"),
('A1-3, A2-1 (Section 6.3)', r"Let $I$ be one of them, and let $j_0$ be large.",
 r"Let $I$ be one of them, and let $j_0$ be the number of Lemma~\ref{l:trans} for $I$; it does not depend on the measure that is chosen below."),
('A2-6', r"These are Borel sets, and we claim that $\varrho(\bigcup_\tau G_\tau)=1$.",
 r"These are Borel sets, because \eqref{e:sep} is a closed condition on $b$ for given $R$ and $n$, and $\alpha(b)$ is continuous. We claim that $\varrho(\bigcup_\tau G_\tau)=1$."),
('A1-6', r"be a point of $[c_i]$ with", r"be the values of $(U,V)$ at a point of $[c_i]$ with"),
('date', r"\date{Version 1.0, 29 December 2026}", r"\date{Version 1.0, " + sys.argv[3] + "}"),
]
for k, a, b in F:
    assert orig.count(a) == 1 and t.count(a) == 1, (k, orig.count(a)); print(k, 'line', orig[:orig.index(a)].count('\n')+1); t = t.replace(a, b)
open(sys.argv[2], 'w', encoding='utf-8').write(t); print(len(F), 'replacements')
