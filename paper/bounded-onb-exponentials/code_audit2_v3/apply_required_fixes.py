"""Audit 2 (v3): applies the required fixes R1-R8 of AUDIT_paper_2_v3.md to a COPY of main.tex given as argv[1]
(used for the test build in /tmp/audit2_v3_fixed; never run on paper/bounded-onb-exponentials/main.tex itself)."""
import sys
p = sys.argv[1]
src = open(p, encoding="utf-8").read()
fixes = [
 (r"$\alpha\ge0.1196$, $0.01413$, $0.001178$ (certified by Sylvester's criterion)",
  r"$\alpha\ge0.11958$, $0.014126$, $0.001178$ (certified by Sylvester's criterion)"),
 (r"for $n\ge n_0$ the proof gives $C=62.65$, $649.49$, $8993.0$",
  r"for $n\ge n_0$ the proof gives $C\le62.65$, $649.50$, $8993.01$"),
 (r"the proof of Theorem~\ref{thm:F} with $\varepsilon=\frac12$ gives $C\le649.49$",
  r"the proof of Theorem~\ref{thm:F} with $\varepsilon=\frac12$ gives $C\le649.5$"),
 (r"is known (Muldoon \cite{Mu}, Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone})",
  r"is known (Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone})"),
 (r"The constants $8.88$ and $5266$ were checked by the audit only.",
  r"The constants $8.88$ and $5266$ were checked by the audit only. The constants that only a reconstruction obtained, namely $2.86$ and the sharper bound after Lemma~\ref{lem:JA} (second pass), and $177$, $10.72$, $T_i\le2.62,\ 13.39,\ 18.57$ and $2190$ (fourth pass), were not checked by the adversarial audits, and their proofs are not given here; we quote them without proof, and nothing in this paper depends on them."),
 (r"An independent proof (Section~\ref{subsec:verification}) gives $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$.",
  r"The blind reconstruction (Section~\ref{subsec:verification}) reports the smaller bounds $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$; these were not audited and are not proved here."),
 (r"\emph{Cancellation is needed.} Write the degree-order",
  r"\emph{Cancellation appears to be needed} (numerical evidence). Write the degree-order"),
 (r"grow with $n$, roughly like $n^{1/2}$ in the range computed: from $3.75$ to $4.85$",
  r"grow with $n$ in the cases computed: from $3.75$ to $4.85$"),
 (r"as $n=m$ goes from $32$ to $64$ (\texttt{equal\_l1.py})",
  r"as $n=m$ goes from $32$ to $64$, that is, by the factors $1.29$ and $1.38$, against $2^{1/2}=1.41$ for growth like $n^{1/2}$ (only these two values of $n$ were computed; \texttt{equal\_l1.py})"),
 (r"So $b_L\sum_k|Q_{kj}|$, the quantity behind Lemma~\ref{lem:criteria}(b) and every bound through absolute values of coefficients, is off by a factor that grows with $n$, and a proof for $m\asymp n$ must use cancellation in $\sum_kQ_{kj}U_k(t)$,",
  r"So, in the computed cases, $b_L\sum_k|Q_{kj}|$, the quantity behind Lemma~\ref{lem:criteria}(b) and every bound through absolute values of the coefficients of this basis, is off by a factor that grows with $n$. This suggests that a proof for $m\asymp n$ has to use cancellation in $\sum_kQ_{kj}U_k(t)$,"),
 (r"through a quantity that degrades exponentially in $m$:",
  r"through a quantity that, numerically, degrades exponentially in $m$:"),
 (r"So the method of Proposition~\ref{prop:HDm} cannot be uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point.",
  r"This suggests that the method of Proposition~\ref{prop:HDm} cannot be made uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point."),
 (r"The results were checked in three passes, each consisting of an adversarial audit, which tried to break the statements and their proofs, and an independent blind reconstruction, which proved the statements without access to the proofs.",
  r"The results come from four passes. Nothing from the third pass is used; each of the other three was checked by an adversarial audit, which tried to break the statements and their proofs, and by an independent blind reconstruction, which proved the statements without access to the proofs."),
 (r"In the third pass, for Section~\ref{sec:twoclusters},",
  r"In the fourth pass, for Section~\ref{sec:twoclusters},"),
 (r"By Theorem~\ref{thm:H}(b) the essential case is $m\asymp n$.",
  r"By Theorem~\ref{thm:H}(b) the essential case is that of two large clusters, $\min(n,m)\to\infty$; Problem~\ref{prob:two} is the case $m=n$."),
 (r"numerically the bases of the proofs are bounded on $I$ by $1.69$ for all computed $m\le8$, giving good-pair constants at most $1.50$ (Remark~\ref{rem:fixedm})",
  r"numerically, for all computed $m\le8$, the second blocks of the bases of the proofs are bounded on $I$ by $1.69$ and the Chebyshev block by $b_{1.24}=1.6912$, giving good-pair constants at most $1.503$ (Remark~\ref{rem:fixedm})"),
 (r"The largest supremum on $I$ is $1.686$, below $b_{1.24}=1.691$; the corresponding good-pair constants are at most $1.50$.",
  r"The largest supremum on $I$ of these functions is $1.686$, below $b_{1.24}=1.691$; since the Chebyshev block reaches $1.6912$ on $I$ for $n\ge128$, the corresponding good-pair constants are at most $b_{1.24}(m_{1.24}M_{1.24})^{1/4}<1.503$."),
]
for old, new in fixes:
    assert src.count(old) == 1, old
    src = src.replace(old, new)
    assert src.count(new) == 1, new
open(p, "w", encoding="utf-8").write(src)
print(len(fixes), "fixes applied")
