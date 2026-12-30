# Curated by Paata Ivanisvili
# Applies the fixes of the two paper audits to main.tex, version 1.0 (md5 619cdf918bb30edbd2fe2f426d11ce3b).
# A1 = report 1 (n055_AUDIT_paper_II_1.md), A2 = report 2 (n055_AUDIT_paper_II_2.md), C = CORRECTIONS_for_merge.md.
import hashlib, re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest() == '619cdf918bb30edbd2fe2f426d11ce3b'

def rep(name, old, new):
    global t
    assert t.count(old) == 1, (name, t.count(old))
    t = t.replace(old, new)
    print('applied:', name)

rep('A2-1 abstract',
 r"For $s=3$ the new tool is a theorem on $\R^4$: a measure on which the $3$-Riesz transform vanishes in the weak sense and whose density decays like $R^{-3/4}$ at infinity is zero.",
 r"For $s=3$ the new tool is a theorem on $\R^4$: a measure that satisfies a mild condition at small scales, on which the $3$-Riesz transform vanishes in the weak sense and whose density decays like $R^{-3/4}$ at infinity, is zero.")
rep('A2-1 Section 12.1',
 r"It says that the density of a measure on $\R^4$ with vanishing $3$-Riesz transform cannot decay like $R^{-3/4}$, or faster, at infinity.",
 r"It says that the density of a nonzero measure on $\R^4$ with vanishing $3$-Riesz transform cannot decay like $R^{-3/4}$, or faster, at infinity, if the measure satisfies a mild condition at small scales.")
rep('A1-1, A2-4, C1 Table 1, cell',
 r"$3<s<5$, $s\ne4$&$\frac{2s-1}3$&&Theorem~\ref{t:nonint}\\",
 r"$3<s<5$, $s\ne4$&$\frac{2s-1}3$&see the text&Theorem~\ref{t:nonint}\\")
rep('A1-1, A2-4, C1 Table 1, text',
 "\\end{tabular}\n\\end{table}\n\n\\subsection{The idea of the proof for \\texorpdfstring{$s>3$}{s>3}}\\label{ss:idea}",
 "\\end{tabular}\n\\end{table}\n\n"
 r"For $3<s<\frac{11}3$ and $4<s<\frac{13}3$, if $s\ge d-3$ or $d\le11$, the first part has the larger exponent $\frac{3s+(s-1)u}{3+2u}$ with $u=3s-2\lceil s\rceil$ \cite[Theorem~1.1 and Table~1]{I}. For $s=5$ it gives all $g<\frac83+\eps(d)$ with some $\eps(d)>0$, in every dimension."
 "\n\n\\subsection{The idea of the proof for \\texorpdfstring{$s>3$}{s>3}}\\label{ss:idea}")
rep('A2-2 (A1, optional 1) Section 1.6',
 r"The last sentence of the question, $\eps=\frac s2$, is open for all $s$ for which there is a nonzero measure of this kind. For integers $s$ the measures $c\,\cH^s$ on $s$-planes are of this kind.",
 r"The last sentence of the question asks for $\eps=\frac s2$. For integers $s$ the measures $c\,\cH^s$ on $s$-planes, $c>0$, are nice and reflectionless; so it has to be read as $\mu(B(0,R))\ge c(\mu)R^s$ for all large $R$ with some $c(\mu)>0$. In this form it is open for all $s$ for which there is a nonzero nice reflectionless measure.")
rep('A2-5 Section 1.6',
 r"We also do not know the best exponents for which Theorem~\ref{t:new} is true.",
 r"We also do not know the best exponents for which Theorem~\ref{t:new} is true. Along a sequence of radii larger exponents are known \cite{CI,PG,AD,SO}.")
rep('A1-2 Section 2.1',
 r"and that $0\in E:=\supp\mu$. $T$ is a large radius.",
 r"and that $0\in E:=\supp\mu$. The last condition is no restriction: if $x_0\in\supp\mu$, then $\mu(B(x_0,R))\le\mu(B(0,R+|x_0|))$, and so a translation changes $\mu(B(0,R))$ only by a bounded shift of $R$. $T$ is a large radius.")
rep('A2-3 Section 2.2',
 r"Let $v$ be a unit vector, $B(z,2\rho)\subset B(0,\frac T{16})$, and let $f$",
 r"Let $v$ be a unit vector, $|z|+2\rho<\frac T{16}$, and let $f$")
rep('A1-4 Lemma 3.3(b)',
 r"(it is stated for $s>3$, but the proof uses only $s>2$)",
 r"(it is stated for $s>3$, but the proof uses only that $2<s<D-1$ and $s\ge D-3$; see \cite[Lemma~2.1]{I} and \cite[Lemma~14.4(b)]{PG})")
rep('A2-3 Lemma 7.3, cut-off in (7.3)',
 r"that is $1$ on $B(0,2\rho)$ and $0$ off $B(0,4\rho)$, with the Lipschitz constant $\frac1{2\rho}$.",
 r"that is $1$ on $B(0,2\rho)$ and $0$ off $B(0,3\rho)$, with the Lipschitz constant $\frac1\rho$.")
rep('A1-3, A2-3, C2 Lemma 7.3',
 r"with $\Omega=B(0,2)$ and $\ph(x)=\min(1,(2-|x|)_+)$",
 r"with $\Omega=B(0,2)$ and $\ph(x)=\min(1,(3-2|x|)_+)$")
rep('A1-4 (16.1)',
 r"there are $A<1$ and $C$ with \cite[Theorem~4.1(b) and Corollary~4.9]{I}",
 r"there are $A<1$ and $C$ with \cite[Theorem~4.1(b) and Corollary~4.9]{I} (the second inequality rests on \cite[Theorem~1.3]{SO})")

n0 = t.count('\n% BLIND')
t = re.sub(r'\n% BLIND[^\n]*', '', t)
assert n0 == 12 and 'BLIND' not in t
print('applied: A1-5, A2 (formal points), C4: 12 comment lines deleted')

for m in 'fB cF cT cW sF sU sT kc qt Qt nms cS cU fA'.split():
    pat = re.compile(r'\n\\newcommand\{\\' + m + r'\}(\[1\])?\{[^\n]*\}(?=\n)')
    assert len(pat.findall(t)) == 1, m
    t = pat.sub('', t)
    assert not re.search(r'\\' + m + r'(?![A-Za-z])', t), m
print('applied: A1-7: 14 unused macros deleted')
open(dst, 'w', encoding='utf-8').write(t)
print('md5', hashlib.md5(t.encode()).hexdigest())
