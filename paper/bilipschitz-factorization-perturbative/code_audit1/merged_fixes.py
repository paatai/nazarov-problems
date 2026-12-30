# Curated by Paata Ivanisvili
# All replacements of the merge of paper audits 1 and 2 (N082), version 1.0 -> 1.1.
# Usage: python3 merged_fixes.py OLD_main.tex NEW_main.tex . A1 = AUDIT_paper_1.md, A2 = AUDIT_paper_2.md, "opt" = optional point.
import hashlib,sys
t=orig=open(sys.argv[1]).read()
assert hashlib.md5(t.encode()).hexdigest()=='692be9ccacfb47deea024ff8b0448ee1'
F=[
('A1-1a',r"If $\varphi$ is given before $F$, then neither $\|Dh\|$ nor",
 r"If $\varphi$ is given before $F$ and is not constant in the disc of radius $\frac12$, then neither $\|Dh\|$ nor"),
('A2-3, A1-1b',r"then for small $q$ the constants must be at least $1+c\|q\|_\infty\log(1/\|q\|_\infty)$, and no constant exists if the smallness of $q$ is measured in the conformally invariant norm",
 r"then for small multiples $q=\lambda q_0$ of a fixed smooth potential $q_0$, $q_0\not\equiv0$ in $\{|z|<\frac12\}$, the constants must be at least $1+c\|q\|_\infty\log(1/\|q\|_\infty)$, where $c>0$ depends on $q_0$; and for solutions $\varphi$ that are bounded from above and below no constant exists if the smallness of $q$ is measured in the conformally invariant norm"),
('A2-opt d',r"by a different method that does not use a map $h$.",r"by a different method, in which no areas are transported by a map $h$."),
('A2-2, A1-2a',r"and for quasiconformal $h$ each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}).",
 r"and for $K$-quasiconformal homeomorphisms $h$ of $\D$ onto $\D$ with $h(0)=0$, with any fixed $K$, each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}; $F$ depends on $K$ and $L$)."),
('A2-3',r"then constants $1+c\|q\|\log(1/\|q\|)$ are impossible (Theorem~\ref{thm:log}).",
 r"then for the potentials $q=\lambda q_0$, $\lambda\to0$, where $q_0$ is smooth and fixed and $q_0\not\equiv0$ in $\frac12\D$, constants $1+c\|q\|\log(1/\|q\|)$ with some $c=c(q_0)>0$ are impossible (Theorem~\ref{thm:log})."),
('A1-2b',r"is open; the answer is no if $\|q\|$ is replaced by the conformally invariant norm (Theorem~\ref{thm:inv}).",
 r"is open; for solutions $\varphi$ that are bounded from above and below by positive constants the answer is no if $\|q\|$ is replaced by the conformally invariant norm (Theorem~\ref{thm:inv})."),
('A2-5',r"If $\det A$ is constant and $A$ is H\"older continuous, then",r"If $A$ is symmetric and H\"older continuous and $\det A$ is constant, then"),
('A1-7',r"For large potentials the logarithmic loss that it causes is sharp \cite{KX26}.",
 r"For large potentials the logarithmic loss that it causes in the estimates of \cite{LMNN25} cannot be avoided \cite{KX26}."),
('A2-4, A1-4a',r"For one fixed positive solution $\varphi$ the particular map",r"For constant $q\ne0$ and one fixed positive solution $\varphi$ the particular map"),
('A2-6',r"Let $\Omega_n=g(D(0,1-\frac1n))$ with a conformal map $g\colon\D\to\Omega$.",
 r"Let $\Omega_n=\mathsf g(D(0,1-\frac1n))$ with a conformal map $\mathsf g\colon\D\to\Omega$ (not the function $g$ of Lemma~\ref{lem:sim})."),
('A2-opt a',r"this is trivial if $\beta(z)=\beta(z')=0$, and otherwise we exchange $z$ and $z'$ if necessary.",
 r"this is trivial if $\beta(z)=\beta(z')=0$. If $\beta(z)=0\ne\beta(z')$, we exchange $z$ and $z'$: by $|\nabla R|\le4$ we have $R(z')\ge(1-2c')R(z)\ge\frac12R(z)$, so $|z-z'|\le c'R(z')$, and $R(z')\le2R(z)$."),
('A1-opt 2',r"the extended function has $C^\alpha$ norm at most $C\kappa$ in $D(0,4)$.",
 r"the extended function has $C^\alpha$ norm at most $C\kappa$ in $D(0,4)$, and $|\mu|\le\kappa$ in $\C$."),
('A2-1, A1-5',r"says that $1-\psi$ solves the original equation $\Delta(1-\psi)+q(1-\psi)=0$. So near the nodal set, and wherever $|\nabla F|$ is not small compared with $|F|/R$, the construction is that of \cite{NPS}, but with a positive solution that depends on the nodal domain and is equal to $1$ on its boundary. The choice of one solution for the whole disc is what makes the map of \cite{NPS} non-Lipschitz: its Beltrami coefficient does not vanish on the nodal set.",
 r"says that $\varphi_1=1-\psi$ solves the original equation $\Delta\varphi_1+q\varphi_1=0$, and $\nabla P-E=(1-\psi)\nabla F+F\nabla\psi=\varphi_1^2\nabla(F/\varphi_1)$ is the divergence free field that is used in \cite{NPS} for the factor $\varphi_1$. The factor of Theorem~\ref{thm:main} is $1/(1+\psi)=\varphi_1+O(\psi^2)$. So near the nodal set, and wherever $|\nabla F|$ is not small compared with $|F|/R$, the construction agrees up to terms of order $\|q\|^2$ with that of \cite{NPS}, but with a positive solution $\varphi_1$ that depends on the nodal domain and is equal to $1$ on its boundary. In \cite{NPS} one solution serves the whole disc; then the Beltrami coefficient does not vanish on the nodal set, and if this solution is not constant in $\frac12\D$, there is no Lipschitz bound that is uniform in $F$ (Theorem~\ref{thm:onesided})."),
('A1-3b',r"The following results are negative results for one $F$ against all positive solutions $\varphi$.",
 r"The following results are negative results for one $F$ against all positive solutions $\varphi$, against all solutions $\varphi$ with two-sided bounds, or against generic ones."),
('A1-3',r"The next theorem gives a negative answer if the smallness of $q$ is measured in the conformally invariant norm $\sup(1-|z|^2)^2|q(z)|$.",
 r"For solutions $\varphi$ that are bounded from above and below by positive constants, the next theorem gives a negative answer if the smallness of $q$ is measured in the conformally invariant norm $\sup(1-|z|^2)^2|q(z)|$."),
('A2-8',r"the map of \cite{NPS} exists and is $C^2$-qc for every $F$",r"the map of \cite{NPS} exists and is $K$-qc with $K=C^2$ for every $F$"),
('A2-7, A1-8',r"because $\varphi$ may vanish on an arc of the circle.)",
 r"because $\varphi$ may vanish on an arc of the circle; see Remark~\ref{rem:allpos}, where the proof is only indicated.)"),
('A2-4, A1-4b',r"whatever solution $\varphi$ one takes after $F$. For $\varphi$ given before $F$ this was shown in \cite{Iv0}.",
 r"whatever solution $\varphi$ with given two-sided bounds one takes after $F$. For constant $q\ne0$ and $\varphi$ given before $F$, the bound for $|Dh_\varphi|$ and two-sided bounds were excluded in \cite{Iv0}; for all smooth $q$ with $q\not\equiv0$ in $\frac12\D$ this is contained in Theorem~\ref{thm:onesided}."),
('A1-6a',r"For later use we note that (S3) gives on $\partial\D$, hence in $\overline{\D}$,",r"For later use we note that (S3) gives on $\partial\D$"),
('A1-6b',r"\sigma M^{-1}\re B\le\varsigma\theta_0+3\eta-\varsigma T-A\cos T\le\pi+3\eta ."+"\n"+r"\end{equation}",
 r"\sigma M^{-1}\re B\le\varsigma\theta_0+3\eta-\varsigma T-A\cos T\le\pi+3\eta ,"+"\n"+r"\end{equation}"+"\n"+r"and by the maximum principle $\sigma M^{-1}\re B\le\pi+3\eta$ in $\overline{\D}$."),
('A2-7 label',r"\begin{remark}"+"\n"+r"If $\mathcal P_C$ is replaced by",r"\begin{remark}\label{rem:allpos}"+"\n"+r"If $\mathcal P_C$ is replaced by"),
('A2-8',r"and $h_\varphi$ is $C^2$-qc.",r"and $h_\varphi$ is $K$-qc with $K=C^2$."),
('A2-8',r"$h_n\to h$, a $C^2$-qc homeomorphism of $\D$ onto $\D$ with the same",r"$h_n\to h$, a $K$-qc homeomorphism of $\D$ onto $\D$, $K=C^2$, with the same"),
]
for k,a,b in F:
    assert orig.count(a)==1 and t.count(a)==1,(k,orig.count(a),t.count(a))
    print('%-13s line %d'%(k,orig[:orig.index(a)].count('\n')+1)); t=t.replace(a,b)
open(sys.argv[2],'w').write(t); print(len(F),'replacements')
