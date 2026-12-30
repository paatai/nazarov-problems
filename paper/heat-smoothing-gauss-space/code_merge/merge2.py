# Curated by Paata Ivanisvili
# step 2 of the merge: paper audit 2 (what is not yet covered), optional items, planned texts for Section 7.1 and Remark 8.1
EX="/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/"; PP=EX+"integration/n213W/paper/"
s=open("/tmp/n213w/v1/m1.tex").read()
def rep(a,b,k=1):
    global s
    assert s.count(a)==k,(s.count(a),a[:90]); s=s.replace(a,b)
# 2.1 quantifiers
rep(r"The constant $2/p$ is best possible, already for functions of one variable.",r"The constant $2/p$ is best possible for all $d$ together, already for functions of one variable.")
rep(r"and here $1/(p-1)$ is the best constant for all dimensions together.",r"and here $1/(p-1)$ is the best constant for all dimensions and all $d$ together.")
i=s.index(r"\item[(c)] The constant $\frac1{p-1}$ is best possible"); j=s.index("\n",i)
s=s[:i]+r"\item[(c)] The constant $\frac1{p-1}$ is best possible for all $n$ and $d$ together: if $\lambda$ is a number such that \textup{(b)} holds for all $n\ge1$ and all real $d>0$, with $\lambda d$ in place of $\frac d{p-1}$, then $\lambda\le\frac1{p-1}$. The same is true for \textup{(a)}."+s[j:]
rep(r"If (a) holds for all $n$ with $\lambda d$ in place of $\frac d{p-1}$, then so does (b), by the argument in Section~\ref{sec:bounds}.",r"If (a) holds for all $n$ and $d$ with $\lambda d$ in place of $\frac d{p-1}$, then so does (b), by the argument in Section~\ref{sec:bounds}.")
# 2.8, 2.9, 2.12
rep(r"This function has at most polynomial growth, and $\int_\R|F(x)|^qdx=2$. By the Phragm\'en--Lindel\"of principle $|F|^q$ is at most the Poisson integral of its boundary values.",r"We have $\int_\R|F(x)|^qdx=2$ and $\log|F(z)|\le\nu\log|z|+O(1)$ for $|z|\to\infty$. So by the Phragm\'en--Lindel\"of principle for $\log|F|$ and by Jensen's inequality $|F|^q$ is at most the Poisson integral of its boundary values.")
rep(r"by Meyer's inequality \cite{Mey84}.",r"by Meyer's inequality \cite{Mey84} and the moment inequality $\|N^{1/2}f\|\le C\|f\|^{1/2}\|Nf\|^{1/2}$ for generators of contraction semigroups.")
rep(r"Part (c) is due to Cortooms \cite[Theorem~5]{Cort26}, in a more precise form with an error term for each $d$. We give a short proof in Section~\ref{sec:sharp}.",r"Part (c) is due to Cortooms: it is contained in the proof of \cite[Theorem~5]{Cort26}, which is stated for the cube, in a more precise form with an error term for each $d$. We give a short proof in Section~\ref{sec:sharp}. Since (b) for all $d$-tails implies (a), the constant in the first inequality of (b) is best possible in the same sense.")
# optional items of audit 2
rep(r"with coefficients in $C^\infty(\overline\Omega)$",r"with coefficients in $C^2(\overline\Omega)$"); rep(r"where $b$ runs through $C^\infty(\overline\Omega)$.",r"where $b$ runs through $C^2(\overline\Omega)$.")
rep(r"for $b\in C^\infty(\overline\Omega)$.",r"for $b\in C^2(\overline\Omega)$."); rep(r"by forms in $\Dom\db^*$ that are smooth on $\overline\Omega$;",r"by forms in $\Dom\db^*$ with coefficients in $C^2(\overline\Omega)$;")
rep(r"The only difference is the rate of decay in the second step,",r"The only essential difference is the rate of decay in the second step,")
rep(r"an affine function $\ell_0$ such that $G_R-\ell_0$",r"an affine function $g_0$ such that $G_R-g_0$"); rep(r"The mean of $\ell_0(\tau_0+\rho\cos\vartheta)$ is $\ell_0(\tau_0)$,",r"The mean of $g_0(\tau_0+\rho\cos\vartheta)$ is $g_0(\tau_0)$,")
rep(r"For functions with frequencies in one dyadic annulus Li states",r"For functions with mean zero on $\T^n$, that is for $d=1$, a bound with a constant that depends only on $p$ is contained in \cite[Proposition~5.5]{HMO17}. For functions with frequencies in one dyadic annulus Li states")
rep(r"By the central limit theorem and Newton's identities $\|f_M\|_p\to\|f\|_p$",r"By the central limit theorem, Newton's identities and uniform bounds for all moments, $\|f_M\|_p\to\|f\|_p$")
open("/tmp/n213w/v1/m2.tex","w").write(s); print("ok",len(s))
