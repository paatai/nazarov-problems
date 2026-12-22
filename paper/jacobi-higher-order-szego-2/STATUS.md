Curated by Paata Ivanisvili

# STATUS: `paper/jacobi-higher-order-szego-2/` (problem N149, second paper)

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Title.** A Jacobi counterpart of Simon's higher-order Szegő conjecture, II: zeros of multiplicity at most four. 21 pages, 23 references, `amsart`. Draft 1: 22 December 2026, 10:50–11:45 PT. Version 1: 12:35 PT.

**Paper audits.** `AUDIT_paper_1.md` 04965c7d2720507e1b49185244e29a62 (0 fatal, 0 major, 11 minor); `AUDIT_paper_2.md` 6fe83c0368a0e925205434382845ac4c (0 fatal, 0 major, 6 minor). Both read draft 1 line by line, independently, and found every statement correct and every proof complete. **Changes:** `REVISIONS.md`; no theorem, proof or number changed. All fixes of both audits are applied; where both treat the same sentence, the text of audit 1 was taken. Three short additions of the merge (wording before (1.6), credit to Du's Theorem 5.9, one sentence on Theorem 15 of the sheet) and the items 2-2, 2-5, 2-6 have been read only by the author of audit 2, who did the merge.

| File | md5 |
|---|---|
| `main.tex` | 4f87533b2cee0a04e7f8fdab91e70766 |
| `main.pdf` (changes with every build) | 36dc9904a52c93023481d59100510d29 |
| `code_audit1/fixes.diff`, `code_audit2/fixes.diff` | ed4d2329de0985ba4d29f60219b1094e, 30bc9f46fcf2bae40c215b9d4d6955ef |

**Why a second paper.** The first paper (`paper/jacobi-higher-order-szego/`, `main.tex` md5 46313e319d855798f3564dbb7a6d77b7, 24 pages, finished) does not contain these results, and they need about 15 pages of proofs. The second paper is self-contained; from the first one it uses only statements for comparison (Theorems 1–6, Proposition 7.2), never in a proof.

## 1. Sources (md5 when the paper was written)

| File | md5 |
|---|---|
| `problems/N149-…/problem.tex` (Theorems 12–14) | 63edd4ae309f3aa46b79b5b903e78c14 |
| `targets/jacobi-higher-order-general/AUDIT.md` | 82db319595f11b673c70e302799e42fc |
| … `constructor_A.md` (blocks) | 4eb81a07e93db71306460049afa6683d |
| … `constructor_A2.md` (circle, line) | ba4abe9c352d95628b6307d2c11dd05f |
| … `audit_hostile_A.md`, `audit_hostile_A2.md` | 0752f58545e1344ab57109e41efa9ea4, b387db0c29e2824d3166b6814d5a0f08 |
| … `blind_reconstruction_A.md`, `blind_reconstruction_A2.md` | f3b383afb90ad3481d49ebd3b5437c86, 2e26dcea48d19457d7b74e595d439a8a |

**`targets/jacobi-higher-order-criterion/` was not used.** At 11:40 PT the folder holds only a statements file for a blind reader (`blind_statements_A.md`, md5 2c7b4cca9a83a11259ab19d02db1fea8: a zero of multiplicity 4 at the edge 2) and test programs. There is no proof, no audit and no blind report, and nothing of it is on the sheet. The exact criterion for block matrices, which the order mentions together with this folder, is in `targets/jacobi-higher-order-general/constructor_A.md`.

## 2. Statements and their origin

| Paper | Sheet | Both checks cover it in |
|---|---|---|
| Theorem 1 (circle, multiplicities ≤ 2, complex coefficients; decomposition and explicit form) | Theorem 12 and the sentence after it | Theorem C in A2: hostile audit A2, blind A2 (explicit form: blind A2, Section 6, remark; one-line proof in the paper) |
| Theorem 2 (all J; A(±2) ≠ 0; multiplicities ≤ 4; decomposition and local form) | Theorem 13 | Theorems D, D′ in A2: hostile audit A2, blind A2 |
| Corollary 1.1 (one zero 2c of multiplicity 4) | Theorem 13, "One zero" | Corollary 2 in A2, both checks |
| Corollary 1.2 (spectrum [−2,2]) | text after (3) on the sheet | Corollary 1 in A2, both checks |
| Theorem 3 (block Jacobi matrices) | Theorem 14(a) | Theorem A in A, both checks |
| Theorem 4 (second form of the condition) | Theorem 14(b) | Theorem B in A, both checks |
| Remark 1.3 (comparison of weights) | text after Theorem 14 | Corollary in A, both checks |
| Proposition 8.4 (asymptotic form of F) | – | blind A, Theorem A′ (with proof there); complete proof in the paper |
| Example after Corollary 1.1 | not on the sheet | writer's; five lines, proved in the text from Theorem 2 and (7.1) |

No claim goes beyond the sheet, except Proposition 8.4 and the example.

## 3. Which proof was taken, and what is new in the presentation

- Section 2: local terms, truncation, quartic symbol (Lemma 2.2, by residues) as in blind A2.
- **Section 3, Lemma 3.1: proof of the writer.** Both sources use long test sequences or blocks. The paper uses periodic sequences: the mean of the local terms is (2/P)∫W log r dm with the spectral radius r of the period matrix (formula (3.1)); rational angles first, then arbitrary angles by points of finite order in the closed group defined by all relations of length ≤ 6.
- Section 4: as blind A2, Sections 5 and 6, with the sharper constant of constructor A2 in Lemma 3.1.
- **Section 5, Lemmas 5.1(a) and 5.3: proofs of the writer.** H_A ≥ 0 and H_A(Γ(α)) = ½H(α) are deduced from the half-line sum rule of NPVY (their formula (10)) and the Geronimus relations. So no sum rule for two-sided matrices is needed (the sources quote one).
- Section 6: splitting x = Γ(α)+r of constructor A2 (r near the frequencies 0 and π only), written with the forms of blind A2. Lemma 6.2 has the factor δ^{1/3} instead of δ; this is enough.
- Section 7: "(ii) ⇒ (i)" by the lemma on ℓ² errors (Lemma 5.2), as blind A2.
- Section 8: as blind A, Sections 2–5. Section 9: truncation on ℤ (Lemma 5.1(b)) instead of on the half-line; the gauge is part of the statement, so the formulas with L, R, V, N of the sources are not needed.
- Fixes F1 (credits: Golinskii–Zlatoš, Du, Yan, Piao) and the credits to Damanik–Killip–Simon and Missaoui are in Section 1.5. F2 is contained in the wording before Lemma 6.2.

## 4. Checks

| Part of the paper | Checks |
|---|---|
| Theorems 1–4, Corollaries 1.1, 1.2, Remark 1.3 | hostile audit and blind reconstruction of the target; both paper audits |
| Lemmas 3.1, 5.1(a), 5.3 (proofs of the writer), Lemma 6.2 with the factor δ^{1/3}, truncation on ℤ in Section 9 | both paper audits, line by line |
| Proposition 8.4 | blind reconstruction A (Theorem A′); both paper audits |
| Example after Corollary 1.1; example after Theorem 1 (audit 2) | first: both paper audits; second: only audit 2, one-line computation |

Numerical checks by both auditors, with separate programs: `code_audit1/`, `code_audit2/`.

## 5. Checks by the writer

All formulas were derived again by hand. Numerical tests (evidence only, not part of the paper, programs in /tmp): formula (3.1) (9 digits); Lemma 2.2 against the quartic coefficient of the local terms (5 digits); Lemma 3.1 for three resonant points of type 2 and one of type 1 (the two sides approach equality as t → 0); Lemma 5.3 for A = (x−0.7)⁴(x+0.4)² (13 digits); the constants in Corollary 1.1 for c = 0.55, −0.3, 0 (H_A of wave packets of amplitude ε is of order ε⁵ with them, and of order ε³ if one constant is changed by 20 per cent); vanishing of the projections of degree 2 and 3 in Lemma 6.2, also for ω_1+2ω_2 = π; Lemma 8.1, Proposition 8.4 and (9.2) for random blocks, m = 1, 2, 3.

Bibliographic data: new entries (Damanik–Killip–Simon, Gamboa–Nagel–Rouault 2019, Missaoui, Rouault) checked with Crossref and arXiv; theorem numbers of Simon–Zlatoš, Golinskii–Zlatoš, Lukic, Du, Breuer–Simon–Zeitouni, Damanik–Killip–Simon and NPVY checked in the texts. The other entries are those of the first paper. arXiv:2601.12332 is marked as withdrawn on arXiv.

## 6. Open (Section 1.7 of the paper)

(1) A zero of A of multiplicity at least 6 in (−2,2). (2) A(2)A(−2) = 0 and some zero of A in [−2,2] of multiplicity at least 4 (zeros at ±2 of multiplicity at least 4; multiplicity 4 in (−2,2) together with a double zero at 2 or −2). In case (1) with A(±2) ≠ 0 the condition is known for dj ∈ ℓ⁶ (Theorem 15 of the sheet, 12:27 PT); the paper mentions this and does not prove it. Theorem 15 is planned as a new section of this paper.

## 7. Proposed dated note for the first paper (not applied)

Written before Theorem 15 of the sheet was recorded. If the note is used, add that for A(±2) ≠ 0 the case dj ∈ ℓ⁶ is settled for zeros of every multiplicity in (−2,2).

The first paper calls the case of one zero x_0 ≠ 0 of multiplicity 4 open (Section 1.6 "What is open", Section 10, items 1 and 2). This is outdated. Proposed replacements for `paper/jacobi-higher-order-szego/main.tex` (md5 46313e319d855798f3564dbb7a6d77b7); each old text occurs exactly once, and a copy with all four changes compiles without warnings (24 pages).

(a) Old: `This is open even for one zero of multiplicity $4$ at a point $x_0\ne0$. More comments are in Section~\ref{s:open}.`
New:

```latex
More comments are in Section~\ref{s:open}.

\emph{Note added on 22 December 2026.} If $A(\pm2)\ne0$ and all zeros of $A$ in $(-2,2)$ have multiplicity at most $4$, the exact condition for all $J\in\cJ$ is given in the companion paper \cite{II}. There $\ddj$ is replaced in \eqref{eq:r2} by $\ddj-B(\ddj)$ with an explicit quadratic expression $B$. The problem remains open if $A$ has a zero of multiplicity at least $6$ in $(-2,2)$, and if $A(2)A(-2)=0$ and some zero of $A$ in $[-2,2]$ has multiplicity at least $4$.
```

(b) Old: `The problem in Section~\ref{ss:open} remains open: to characterize $\Lambda_A(J)<\infty$ for all $J\in\cJ$ if $A$ has a zero of multiplicity at least $4$ in $[-2,2]$ and is not as in Theorem~\ref{thm:x4}.`
New:

```latex
The problem in Section~\ref{ss:open} is to characterize $\Lambda_A(J)<\infty$ for all $J\in\cJ$ if $A$ has a zero of multiplicity at least $4$ in $[-2,2]$ and is not as in Theorem~\ref{thm:x4}; for the cases that are solved in \cite{II} see the note there.
```

(c) Old: `This is not known even if $A$ has only one zero $x_0\ne0$ in $[-2,2]$ and $x_0$ has multiplicity $4$; then \eqref{eq:C} and \eqref{eq:lj} are the same condition. We also do not know a formulation in terms of $p_n$ and $q_n$, or a version for matrices with eigenvalues outside $[-2,2]$.`
New:

```latex
If $A(\pm2)\ne0$ and all zeros of $A$ in $(-2,2)$ have multiplicity at most $4$, then \eqref{eq:C} and \eqref{eq:lj} are the same condition, and the answer is yes \cite{II}; the formulation in terms of $p_n$ and $q_n$ given there is valid for all $J\in\cJ$. In the other cases the question is open, and we do not know a formulation in terms of $p_n$ and $q_n$, or a version for matrices with eigenvalues outside $[-2,2]$.
```

(d) New entry before `\bibitem{JS}`:

```latex
\bibitem{II}
Curated by Paata Ivanisvili, \emph{A Jacobi counterpart of Simon's higher-order Szeg\H{o} conjecture, II: zeros of multiplicity at most four}, companion paper, 2026 (\path{paper/jacobi-higher-order-szego-2/main.pdf} in the same repository).
```
