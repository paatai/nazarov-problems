Curated by Paata Ivanisvili

# Revisions: paper/positivity-volume-analytic

## Version 1.1 (02:57 PT, 22 December 2026): priority of Wang for harmonic functions; the paper stays FINAL

Reason: the proof of Z. Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, arXiv:2609.11444v2 (22 September 2026, unrefereed), Theorem 1.6 and Proposition 6.6, was read completely by two readers of this project, independently (`catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`): correct, with one small repair. Version 1 said "claims" and called the result ours in Section 1.1. Now the paper says "proves", gives both dates, and says that Theorem 3 is due to Wang and that only the proof is ours.

1. **Abstract.** "We also prove the corresponding sharp bound" is now "We also give a proof of the corresponding sharp bound". Old: "The bound for harmonic functions and its sharpness were first claimed in an unrefereed preprint of Wang; our proofs follow the same scheme, but they do not depend on that preprint." New: "The bound for harmonic functions and its sharpness are due to Wang (unrefereed preprint, September 2026); our proofs are later and follow the same scheme, but they do not depend on that preprint." After "which answers a question of Nazarov" new: "; the positive answer also follows from Wang's theorem".
2. **Section 1.1, last sentence.** Old: "We determine the optimal order in the questions about harmonic functions and polynomials, and we prove the corresponding bound for eigenfunctions if the metric is real-analytic." New: "The question about harmonic functions was first answered by Wang [Wa]. We give another, later proof; we determine the optimal order for polynomials; and we prove the corresponding bound for eigenfunctions if the metric is real-analytic."
3. **Before Theorem 3.** Old: "It was claimed before by Wang [Wa]; see Section 1.3." New: "It is due to Wang [Wa]; see Section 1.3. We give another proof."
4. **Section 1.3, paragraph "Harmonic functions: priority"** (before: "Harmonic functions"). "An unrefereed preprint of Wang claims the following" is now "The question about harmonic functions was first answered by Wang, in version 2 of the unrefereed preprint [Wa], dated 22 September 2026. He proves the following"; "It also claims" is now "He also proves". Old: "and for them the priority is Wang's. They appear in version 2 of the preprint (22 September 2026); version 1 (10 September 2026) treats only the volume of nodal sets." New: "The proofs in the present paper were found in December 2026, when [Wa] was known to us. So the priority for Theorem 3 is Wang's; only the proof given here is ours. Version 1 of [Wa] (10 September 2026) treats only the volume of nodal sets."
5. **Section 1.3, next paragraph.** New sentence: "In particular, the positive answer to Nazarov's question is a consequence of Wang's theorem."
6. **Reference [Wa]:** "unrefereed preprint, version 2, 22 September 2026, arXiv:2609.11444v2". Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number changed (all labels, theorem environments and references are in the same order; compared by script). The sentence "They are new as far as we know" on Theorems 1 and 2 (eigenfunctions) stays: the searches were repeated on 22 December 2026, and nothing was found. **The new sentences were not read by the paper auditors.**

Not in the paper, on purpose: the small repair in Wang's proof (an estimate of Donnelly and Fefferman, Proposition 5.11, is used there for more general cubes than printed; see Section 4 of `deep_check_N227_B.md`), and the second proof of this project by a different method (`targets/positivity-volume-analytic/blind_reconstruction_A.md`; idea on the sheet N227).

md5: `main.tex` 8707491b9981c0f8728263f316f63218, `main.pdf` 75b865f27196f6a55309f22d810ad5cd (17 pages). Version 1: `main.tex` 4c8b8b1e84ad0a6f42a653bd05bd97d3, `main.pdf` 0520549dabf0e2fa9d4ee70a0f5202c1. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (19:40 PT, 29 December 2026): smooth metrics; the paper stays FINAL

1. `main.tex`, line 41 (version line; changed)
   - Old:
```
\date{Version 1.1, 22 December 2026}
```
   - New:
```
\date{Version 1.2, 29 December 2026}
```
2. `main.tex`, line 47 (abstract, last sentence; changed)
   - Old:
```
For metrics that are smooth but not real-analytic the problem remains open, as far as we know.
```
   - New:
```
For metrics that are smooth but not real-analytic no bound by a power of $\log\lambda$ holds in general, by a later companion paper; see the note in Section~1.5.
```
3. `main.tex`, line 157 (Section 1.5, paragraph "Smooth metrics"; inserted)
```
(Note added on 29 December 2026: for smooth metrics no bound by a power of $\log\lambda$ holds in general. For every $n\ge3$ every neighbourhood of the round metric on $\Sn^n$ in the $C^\infty$ topology contains a smooth metric with eigenfunctions $f_j$, $\lambda_j\to\infty$, and balls of radius comparable to $\lambda_j^{-1/2}$, centred at zeros of $f_j$, of which $\{f_j>0\}$ fills at most the fraction $\lambda_j^{-c}$, where $c=c(n)>0$ \cite[Theorem~1.1]{Iv2}. For all smooth metrics the exponent of \cite{Ma} can be improved to $\frac{n-2}4$, up to a power of $\log\lambda$; this is announced in \cite[Section~1.3]{Iv2}. The optimal exponent is open.)
```
4. `main.tex`, line 754 (bibliography; inserted)
```
\bibitem{Iv2}
Curated by Paata Ivanisvili, \emph{Power-law local asymmetry of {L}aplace eigenfunctions on smooth manifolds of dimension at least three}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `b2b7146f054dd8dd4091e5a60014a11d`, `main.pdf` md5 `980de2c3d5d0da68797427a14c4cb469`, 17 pages.

## Version 1.3 (20:50 PT, 29 December 2026): smooth metrics, wording; the paper stays FINAL

1. `main.tex`, line 41 (version line; changed)
   - Old:
```
\date{Version 1.2, 29 December 2026}
```
   - New:
```
\date{Version 1.3, 29 December 2026}
```
2. `main.tex`, line 157 (Section 1.5, paragraph "Smooth metrics", first sentence; changed)
   - Old:
```
For metrics that are smooth but not real-analytic we have no result, and the best bound known to us is that of \cite{Ma}.
```
   - New:
```
For metrics that are smooth but not real-analytic we had no result when this paper was written, and the best bound known to us was that of \cite{Ma}.
```
3. `main.tex`, line 157 (the same paragraph, note of 29 December 2026; changed)
   - Old:
```
up to a power of $\log\lambda$; this is announced in \cite[Section~1.3]{Iv2}.
```
   - New:
```
up to a power of $\log\lambda$; see \cite[Theorem~A.1]{Iv2}.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `bb2da65dfdafe6b3b531ae2e3542be79`, `main.pdf` md5 `32cde3a20d32b50aed1c8d36e9e6afd8`, 17 pages.
