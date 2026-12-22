# Revisions — paper/sqg-gradient-growth

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH MINOR REVISIONS)

Every required change of both audits is applied; no optional change that alters content was taken. Page count unchanged (15 pp.).

| Change | Location | New text (summary) |
|---|---|---|
| Audit 1 R1 = Audit 2 R1 | Proof of Lemma 4.1 | "With r = ℓt, \|ω′(r)\| r dr = ℓ⁻²\|4 − 3t\| t⁻⁴ dt, and" |
| Audit 2 R2 | Theorem 2.2 and the paragraph after it | Header now cites [CMT94] only; added: "Local existence and uniqueness for H^k data, k ≥ 3, are also stated in [Wu97, Prop. 2.1]; [Wu97, §2] attributes the continuation criterion to [CMT94]." |
| Audit 2 R3 | §1.5 | "… there is no explicit lower bound tending to infinity, lim_{M→∞} G_𝕋(M) = ∞ is proved only conditionally (Theorem D), and G_ℝ(M) → ∞ is not proved." |
| Audit 2 R4 | §1.4 | [DEJ, Theorem 3.10] is no longer listed as proved: "Drivas, Elgindi and Jeong [DEJ, Theorem 3.10] stated growth of the L¹ norm of the gradient, in the form 'blow-up or linear growth'; its published proof uses [DEJ, Theorem 2.5], to which the revision [DEJ, v3] gives a counterexample." |
| Audit 2 R5 | After Corollary E | "Equivalently" → "In particular" |
| Audit 1 R2 + Audit 2 R6 (merged) | §7, after Table 1 | "By the proof of Corollary 5.5, R(MΘ₀) → ∞ as M → ∞ whenever the inviscid solution from Θ₀ has unbounded Lipschitz norm; computations with two data and M ≤ 96 cannot decide this and say nothing about the limit of G. The numbers show …" (replaces the false "A fixed datum cannot give G → ∞") |
| Audit 1 R3 = Audit 2 R7 | Remark 8.5 | "transported by a steady divergence-free velocity field u with the same symmetries" |
| Audit 1 R4 | §1.3, after Theorem C | "Letting M → ∞ in the proof of Theorem C we obtain (Corollary 5.5)" |
| STATUS | `STATUS.md` | §1.5 now states the conditional status (as STATUS already claimed); the [Wu97] note updated; md5 values and audit record added. |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 789568179059fe732748b9a504e182c2; `main.pdf` md5 bfac5afdbcd44bb65dc91663e45a762c.

## Version 1.1 (00:22 PT, 22 December 2026): one credit and status sentences

Reason: the inviscid blow-up problem N169 is solved in the literature; see `catalog/recheck/paper_credit_updates_C.md`.

1. Abstract.
   - Old: `which is contained in an unrefereed 2026 revision of their published paper. Moreover,`
   - New: `which is contained in an unrefereed 2026 revision of their published paper. The same conclusion follows from the recent theorem of Silvestre (unrefereed) that smooth periodic solutions of the inviscid equation can blow up in finite time. Moreover,`
2. Section 1.3, before Theorem D.
   - Old: `We therefore state the consequence as a conditional result.`
   - New: `We therefore state the consequence as a conditional result. A second source for its hypothesis is the theorem of Silvestre \cite[Theorem~1.1]{Sil26} on finite-time blow-up for the inviscid equation on $\T^2$, an unrefereed manuscript of December 2026; see the note after the proof of Theorem~\ref{thm:D}.`
3. Section 1.4, the inviscid equation.
   - Old: `Only the result of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form.`
   - New: `Among these results only that of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form. In December 2026 Silvestre \cite[Theorem~1.1]{Sil26} (unrefereed manuscript) proved that there is a smooth datum on $\T^2$ whose inviscid solution has a finite maximal time $T^*$, with $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$.`
4. Section 1.5, what remains open.
   - Old: `$\lim_{M\to\infty}G_\T(M)=\infty$ is proved only conditionally (Theorem~\ref{thm:D}), and`
   - New: `$\lim_{M\to\infty}G_\T(M)=\infty$ rests on unrefereed theorems on the inviscid equation (Theorem~\ref{thm:D} and the note after its proof), and`
5. Note after the proof of Theorem D. Inserted: `\emph{Note added in version 1.1 (December 2026).} Hypothesis~\ref{hyp:H} also follows from the theorem of Silvestre \cite[Theorem~1.1]{Sil26}: there is a function $\Theta_0\in C^\infty(\T^2)$ with zero average whose inviscid solution $\Theta$ has a finite maximal time $T^*$ of smooth existence, and $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$. So $\sup_{s<T^*}\|\nabla\Theta(s)\|_\infty=\infty$, and Theorem~\ref{thm:D} gives $\lim_{M\to\infty}G_\T(M)=\infty$ independently of \cite{DEJ}. The manuscript is unrefereed; two readers of our project have checked its complete proof independently of each other and found no gap \cite{N169}. It gives no information on the growth of the norms before $T^*$. Hence it gives no rate for $G_\T$, and it does not verify the hypotheses of Corollary~\ref{cor:E}. For the plane, two further unrefereed preprints, which we have not checked, claim blow-up from compactly supported smooth data (see \cite{N169}); by Remark~\ref{rem:plane} this would give $\lim_{M\to\infty}G_\R(M)=\infty$.`
6. Acknowledgment.
   - Old: `This work was done with Grok Bot and Cursor agents.`
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
7. References [N169], [Sil26]. Inserted: `\bibitem[N169]{N169} Curated by Paata Ivanisvili, \emph{Finite-time blow-up for inviscid SQG from smooth data}, problem sheet N169 of a collection of open problems found in the papers of F.~Nazarov, December 2026. \bibitem[Sil26]{Sil26} L.~Silvestre, \emph{Formation of singularities for the surface quasi-geostrophic equation}, preliminary version, December 2026, \url{https://math.uchicago.edu/~luis/sqg.pdf} (unrefereed; automated assistance disclosed by the author).`
8. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` c298a207fe5145f01176eb02fbdff34a, `main.pdf` 2edb35d5b32502779cff7c0ab7ba9a42. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
