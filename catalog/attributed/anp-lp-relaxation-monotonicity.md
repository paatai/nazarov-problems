# Is the asynchronous ℓ^p-relaxation consensus time monotone in p? (Amir–Nazarov–Peres)

**Status: OPEN.** There is a partial comparison result (Gan 2026) for worst-case profiles, with a logarithmic loss.

## Origin
G. Amir, F. Nazarov, Y. Peres, *Convergence rate of ℓ^p-energy minimization on graphs: sharp polynomial bounds and a phase transition at p=3*, arXiv:2508.19411 (2025).

**The dynamics.** At each step a uniformly random vertex \(v\) replaces its value \(f(v)\) by the minimiser of \(\sum_{w\sim v}|f(w)-x|^p\). The \(\epsilon\)-consensus time is \(\tau_p(\epsilon)=\min\{t:\operatorname{osc}f_t\le\epsilon\}\).

**Main result.** For fixed \(1<p<\infty\), \(\mathbb E\tau_p(\epsilon)\le C_pn^{\beta_p}\log(n/\epsilon)\), with \(\beta_p=\max\{\frac{2p}{p-1},3\}\), and the exponent is sharp.

§6, "Open problems and concluding remarks", verbatim:
> "The upper and lower bounds in our main theorems suggest that the \(\epsilon\)-consensus time should be monotone decreasing in \(p\).
> **Question.** Is there an absolute constant \(C\) such that for every choice of integer \(n> 1\), connected graph \(G\) with \(n\) vertices, initial profile \(f_0\) and \(\epsilon>0\), for every \(1<p_1<p_2<\infty\), we have \(\E[\tau_{p_2}(\epsilon)]\leq C\E[\tau_{p_1}(\epsilon)]\)?"

The same section asks a second question, about \(\tau^*_p(\epsilon)\), the time to come within \(\epsilon\) of the \(p\)-harmonic extension when boundary values are prescribed:
> "**Question.** Given \(1<p<\infty\), what can be said about the asymptotics of \(\tau_p^*(\epsilon)\)? For \(p>2\), we expect that there are absolute constants \(C_p,\beta^*_p\) such that for every connected graph \(G=(V\cup B,E)\) with \(|V|=n\) inner vertices, every initial profile \(f_0\) and every \(\epsilon>0\), \(\E[\tau_p^*(\epsilon) ] < C_p n^{\beta^*_p} \log\frac{1}{\epsilon}\); we conjecture that this holds with \(\beta^*_p=\beta_p\)."

## Citing work
Chenyu Gan, *Consensus time for asynchronous ℓ^p relaxation: graph dependence*, arXiv:2609.03856 (2026).

## Attributing text (verbatim)
Gan, Introduction:
> "Amir, Nazarov, and Peres introduced the asynchronous \(\ell^p\) relaxation [ANP]."

Gan, §"Conclusion and open problems":
> "There is also an all-graph consequence beyond the three families. For every \(2\le p<\infty\), Corollary [universal-p-comparison] gives \(\mathsf T_p(G,\epsilon) \le C_p\log(\frac{en}{\epsilon}) \mathsf T_2(G,\epsilon)\), \(0<\epsilon\le\frac12\). This compares independently maximized worst-profile times. It is therefore a partial answer to [ANP, Question 6.1], which asks for a comparison for each common initial profile."

## Restatement
Is there an absolute constant \(C\) such that, for every finite connected graph \(G\), every initial profile \(f_0\), every \(\epsilon>0\) and every \(1<p_1<p_2<\infty\),
\[\mathbb E\,\tau_{p_2}(\epsilon)\le C\,\mathbb E\,\tau_{p_1}(\epsilon)?\]

## Known
- **Worst case over profiles:** \(\sup_{f_0}\mathbb E\tau_p\le C_p\log(en/\epsilon)\sup_{f_0}\mathbb E\tau_2\) for \(p\ge2\) (Gan 2026). The constant depends on \(p\), there is a log loss, the comparison is only with \(p_1=2\), and profiles are maximised independently.
- **Exact orders:** the worst-case exponents \(\beta_p\) decrease in \(p\) (ANP), consistent with monotonicity.
- **Graph families:** boxes, trees and expanders are analysed in Gan 2026. Expanders have time \(\Theta(n\log n)\) for every fixed \(p\).

## Assessment
- **Precision:** precise; the profile-by-profile form is sharply posed.
- **Difficulty:** medium–hard. Coupling dynamics with different \(p\) is not monotone in an obvious way, and the absolute constant (uniform in \(p\) and \(G\)) is demanding.
- **Tractability:** possibly tractable in either direction. Small graphs with tailored profiles can be simulated to look for a counterexample (a family where the ratio blows up). A proof for special classes, such as trees or the cycle, may be within reach. The second (boundary) question is wider open.
