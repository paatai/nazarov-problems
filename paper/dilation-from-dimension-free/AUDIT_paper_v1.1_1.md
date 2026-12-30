Curated by Paata Ivanisvili

**VERDICT: ACCEPT WITH FIXES** (additions of version 1.1; no fatal, no major issue; 2 minor, 4 cosmetic).
Paper: `paper/dilation-from-dimension-free/main.tex`, version 1.1, md5 d40664d063a7a4eba59505930c5a2699 (12 pages; built, no warnings). Sheet: `problems/N104-…/problem.tex`, md5 136aa62c4e2e9e9c40bfda7cdcde4856. Audit of Tuesday 29 December 2026, 22:54–22:59 PT. `n104_AUDIT_paper_2.md` was not opened. I was the hostile auditor of the target; the example without (M) in Proposition 7.3 is mine, so for this part I am not an independent reader.

## 1. Statements

| Statement | Verdict | What I checked |
|---|---|---|
| Diff 1.0 → 1.1 | complete | exactly the changes in REVISIONS.md; no number of version 1.0 changed |
| Lemma 7.1 | VALID | derived again, Section 3; 260 linear programs |
| Localization theorem for s-concave measures (Section 7.2) | VALID WITH FIX (C1) | compared with Theorem 2 of Fradelizi–Guédon (original text) |
| Theorem 7.2 | VALID | Section 3 |
| Proposition 7.3 | VALID | all four cases, every n ≥ 2, and n = 1 for (M), (E), (1.1); see the note above |
| Remark 7.4 | VALID | C = 1−δ works (C3) |
| Text of Section 7, abstract, Section 1.4 | VALID WITH FIXES (F1, F2) | Section 7 is not presented as a new derivation; "We do not answer it" (Section 1.1) and Section 1.4 still fit |
| Sheet: Theorem "implication from (1.1) to (1.3)", its proof, the paragraph on what it says, credits | VALID | the credits there are more complete than in the paper (F1) |

## 2. Issues (line numbers of main.tex)

**F1 (minor, credit), end of Section 7.2, "The localization method goes back …".** The paper names only Fradelizi for the reduction of (1.3) to dimension one. In the sources: Bobkov–Nazarov, Lemmas 3.2 and 3.3, carry it out with a form of the lemma of Lovász and Simonovits for two integrals, first for sets whose complement is a finite union of open balls; and Case 1 of Lemma 7.1 is their "regular case" (proof of Proposition 4.1, (4.6), (4.7)) and Fradelizi's integration by parts. The last sentence of the paragraph is true, but it needs more steps than it says (δ' > δ, a limit of needles). Replace the paragraph by
```latex
The localization method goes back to Lov\'asz and Simonovits \cite{LS} and to Kannan, Lov\'asz and Simonovits \cite{KLS}. The reduction of \eqref{eq:sharp} to dimension one is due to Bobkov and Nazarov \cite[Section~3]{BN}, who use a form of the lemma of \cite{LS} for two integrals and first replace $K\setminus A$ by finite unions of open balls, and to Fradelizi \cite[Section~4]{Fra}, who uses the theorem of \cite{FG} as we do here. The argument of Case~1 in the proof of Lemma~\ref{lem:weights} is also in both papers.
```

**F2 (minor, precision), Section 1.4 and first paragraph of Section 7.** The second statement of Theorem 1.4 contains (1.2) as well, and (1.2) for A_δ is still quoted from Nazarov–Sodin–Volberg. Replace `In Section~\ref{sec:direct} we give a proof of the second statement that does not quote it.` by
```latex
In Section~\ref{sec:direct} we prove \eqref{eq:sharp} for $\flat$ without quoting it.
```
and `In Section~\ref{ss:proofE} the second statement of Theorem~\ref{thm:E} was obtained` by
```latex
In Section~\ref{ss:proofE} the inequality \eqref{eq:sharp} for $\flat$ was obtained
```

**Cosmetic.**
- C1, l. 439: for s = 0 the exponent s/(1−s) is 0 and the condition says nothing. Replace `for which $\psi^{s/(1-s)}$ is affine` by `for which $\psi^{s/(1-s)}$ (for $s=0$: $\log\psi$) is affine`.
- C2, l. 441: give the references in the head of Theorem 7.2: `\begin{theorem}[Bobkov and Nazarov {\cite[Theorem~1.1]{BN}}; Fradelizi {\cite[Theorem~1]{Fra}}]\label{thm:direct}`.
- C3, l. 471 (Remark 7.4): name the constant. Replace `The inequality \eqref{eq:df} implies this for a suitable $C$.` by `The inequality \eqref{eq:df} implies this with $C=1-\delta$, because $(1-t)^\delta\ge1-\delta t-(1-\delta)t^2$ for $0\le t\le1$: in the power series of $1-\delta t-(1-t)^\delta$ all coefficients are nonnegative, their sum is $1-\delta$, and the series starts with $t^2$.` In the last sentence replace `for $|A_\delta|$ close to $|K|$` by `for cores of almost full measure`, because the remark is about ♭.
- C4, l. 463, (P) without (M): the last step is not said. Replace `and on all other lines $P$ is injective.` by `and every other line $L$ is mapped injectively onto a line, to which $T(A,K)$ applies.`

## 3. Own derivation of the points that decide the validity

*Lemma 7.1.* For ℓ nonincreasing and not constant N(t) = (ℓ(t)ⁿ−cⁿ)/(const), c = ℓ(β) ≥ 0, and (rⁿ−cⁿ)^{1/n} is concave; so N^{1/n} is concave with N(α) = 1. Case 1 has its end point in F on the left, where ψ is larger: ψ = ψ(b−)·1 + ∫1_{(a,t)}d(−ψ)(t), so the constraint on initial intervals gives δV((a,b)); the direction is right, and ψ(a) < ∞ because a ∈ J. If D accumulates at α, there is no component of Case 2, b = α, Y = 1, and the sum is δ(1−V(F)); correct. Otherwise b = min F lies in F, and |(α,b)∖A| ≤ δ(b−α) follows with y → α. Sum: 1−V(A) ≤ 1−(δY+1−δ)ⁿ+δYⁿ−δZⁿ. The derivative of r ↦ (δr+1−δ)ⁿ−δrⁿ is nδ((δr+1−δ)^{n−1}−r^{n−1}) ≥ 0 for r ≤ 1, and Z ≤ Y; so Y may be replaced by Z, and the terms δZⁿ cancel. For n = 1 this is |J∖A| ≤ δ|J∖D|.

*Theorem 7.2.* 1_D−w and −λ(G) are upper semicontinuous (D compact, G open in K₀, since K is open). A point mass with f(x) ≥ 0 has x ∈ D ⊂ G. ψ = ℓ^{n−1} with s/(1−s) = 1/(n−1). A point of D ⊂ K on [a,b] and a, b ∈ K₀ give I ⊂ K; no atoms. (7.1) is applied to x ∈ D∩I and y ∈ I ⊂ K with the core computed in K.

*Proposition 7.3, without (M).* T is inherited by preimages; if T(A,K) holds and A contains an interval, then A = K (n = 1). A′ = A∖Q satisfies T, because every line meets Q in a dense set. For x ∉ Q the line of a segment through x meets Q in a countable set, so ν(B∩[y,x)) does not change for measures with a density; for point masses (5.1) always holds (Section 5.1). So |(A′)♭| ≥ |A♯∖Q| = |A♯| ≥ u and |A′| = |A|, for every n ≥ 1. Without (P) the example says nothing for n = 1, and the statement does not claim it.

*Remark 7.4.* The core of the prolonged set contains [x,z′), so t ≤ |x−y|/R; δt+Ct² is nondecreasing for C ≥ 0; hence R(δt+Ct²) ≤ δ|x−y|+C|x−y|²/R.

## 4. Sources, sheet, programs

Read: Bobkov–Nazarov 2007 (Theorem 1.1, Sections 3, 4), Fradelizi 2009 (Theorem 1, Section 4; journal and arXiv text), Fradelizi–Guédon 2004 (Theorems 1, 2), Nazarov–Sodin–Volberg (one-dimensional lemma: sum over the components of the complement of the core). "Fradelizi's proof in a slightly different form" is correct: he has the same reduction and the same two kinds of components, and he sums with a convex function instead of the monotone function of Lemma 7.1. Data of [KLS] and [LS] agree with his bibliography.

Sheet: I found no wrong sentence in the new parts. After the merge only the words "the paper audit of this addition is pending" have to be replaced.

`n104_paper_audit_1_code/lemma71.py`: Lemma 7.1 in 260 random cases (n ≤ 6, D with up to three components and isolated points), worst margin −2·10⁻¹⁶; the inequality in C3 for five values of δ.

## 5. Optional

The first sentence of Section 7 ("This section was added in version 1.1.") can be dropped in the final version; the date line and REVISIONS.md say it.

## 6. Not checked

Sections 1–6 except the new sentences; the proof of the localization theorem; the 1993 and 1995 papers on localization (only quoted for the method).
