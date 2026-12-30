Curated by Paata Ivanisvili

# N017, paper audit no. 2: two-weight-quadratic-tests-line (version 0.9)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 4.
Audited: main.tex, md5 7ee221316a5f23594905f14702ad395b, and the PDF (14 pages). Started 30 December 2026, 01:14 PST, finished 30 December 2026, 01:28 PST.
Not opened: n017_AUDIT_paper_line_1.md, n017_blind_reconstruction.md. The verdict takes [GK, Theorem 1.1] for n = 1 as given (its blind reconstruction is running); for real kernels, and only these are used, it is also Corollary 5.5 of arXiv:2612.37913 (not refereed).

## 1. Table of statements

Every step was derived again from the printed text.

| Statement | Verdict | Remark |
|---|---|---|
| Lemma 2.1 (constant 64) | VALID | test: ratio at most 0.99 |
| Lemma 2.2 (Hardy, atoms allowed) | VALID | parts (a) to (d) cover all pairs x ≠ y; (c) gives 6𝒜; test: norm at most 1.5𝒜 |
| Lemma 2.3 (affine functions) | VALID | 3\|G\| ≤ 3s/128 < s/40; overlap at most 3·6 |
| Theorem 2.4 (p = 2) | VALID, given [GK, 1.1] | [GK, 1.1] is stated for one pair (a,b), as needed; κ_{a/2,2b} = κ |
| Lemma 3.1 (a), (b), (c) | VALID | |
| Lemma 3.2 (tests of suppressed kernels) | VALID | ρ ≤ 2¹⁴\|J\|/63 < 2⁹\|J\|; φ ≥ 3·2¹⁰\|J\| on J* |
| Lemma 4.1 (change of measure) | VALID | C_* enters only through (4.2); order ε → λ, t → M is right; in Case 2 only φ′ ≥ ω is used |
| Proposition 4.2 (Tb) | VALID WITH FIX (2) | second application with the sides exchanged is right; one hypothesis is not mentioned. Test (900 examples, common atoms): norm at most 0.44 of the right side |
| Lemmas 5.1, 5.2 | VALID | |
| Lemma 5.3 (selection of u) | VALID | the functions in the minimax argument are finite; one u for all pairs and all ε |
| Section 6, Theorem 1.1 | VALID | |
| Lemma 7.1 | VALID | one pair (a,b) for a finite family is enough |
| Lemma 7.2, (7.4), (7.5) | VALID | N = 10Λ gives (4Λ+1)/N ≤ ½; indices next to s_n, s_{n+1} are right. Test for u = v = 1: 𝒜² ≤ 3.3 K₁ |
| Theorem 1.2 | VALID | test for p = 4 and complex kernels: no contradiction |
| Proposition 8.1 | VALID as printed | but it does not cover the sentence before it, see (1) |

The points that only the integrator had read (STATUS.md, differences 1 to 5) are among these; they are correct.

## 2. Necessary changes

Tested: a copy with all six changes compiles (14 pages, no warning).

**1 (minor; Section 8.1, lines 621, 623, 630).** The text says "For p ≠ 2 this is false", but Proposition 8.1 excludes p′−1 ∈ {2,…,N}. For these p the functional ℓ is no example: for p = 3/2, N = 2 the test function q = x² gives its whole norm. With x^j in place of x all p ≠ 2 are covered (own proof below the texts; numerical test for p = 3/2, N = 2 and p = 4/3, N = 3).

- Line 621. *Old:* `$q$ is a polynomial and $S$ a cube. For $p\ne2$ this is false, even for linear functionals and quadratic tests.` *New:* `$q$ is a polynomial of bounded degree and $S$ a cube. For $p\ne2$ this is false, even on the line and for linear functionals and quadratic tests.`
- Line 623. *Old:* `Let $1<p<\infty$, $N\ge1$, $p'-1\notin\{0,1,\dots,N\}$, $\sigma_M=\sum_{m=0}^M2^{mp'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x\,d\sigma_M(x)$.` *New:* `Let $1<p<\infty$, $p\ne2$ and $N\ge1$. Let $j=1$ if $p>2$ and $j=N$ if $p<2$, and let $\sigma_M=\sum_{m=0}^M2^{mjp'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x^j\,d\sigma_M(x)$.`
- Line 630, first sentence. *Old:* `For a function $f$ let $F_m=2^{m(p'-1)}f(2^{-m})$, … because $p(p'-1)=p'$, and` *New:* `Let $\theta=j(p'-1)$, and for a function $f$ let $F_m=2^{m\theta}f(2^{-m})$, … because $p\theta=jp'$, and`
- Line 630, later. *Old:* `2^{m(p'-1-l)}` *New:* `2^{m(\theta-l)}`. *Old:* `(\tau-2^{p'-1-l})$. By assumption $P(1)\ne0$.` *New:* `(\tau-2^{\theta-l})$. Then $P(1)\ne0$, because $\theta\notin\{0,1,\dots,N\}$: if $p>2$, then $\theta=p'-1\in(0,1)$, and if $p<2$, then $\theta=N(p'-1)>N$.`

The rest of the proof and the sentence after the proposition stay as they are: ℓ(f) = Σ 2^{−mj}2^{mjp′}f(2^{−m}) = ΣF_m, and |F_m|^p = 2^{mjp′}|f(2^{−m})|^p.

**2 (minor; proof of Proposition 4.2, line 388).** Lemma 4.1 asks for f ∈ L²(β) for all pairs of 𝔅. In the second application this is not checked. *Old:* `with the given constants in the role of $\fB$.` *New:* `with the given constants in the role of $\fB$; for these pairs $g\in L^2(\alpha)$, by \eqref{eq:R} for an interval that contains the support of $\alpha$.`

**3 (cosmetic; Section 8.2, line 638).** [GK, Theorem 1.3(ii)] speaks of T_a, the text of T_{a,b}. *Old:* `such an estimate is false \cite[Theorem~1.3(ii)]{GK}.` *New:* `such an estimate is false: see \cite[Theorem~1.3(ii)]{GK}, where the truncations $T_a$ are used; the proof there uses only the size of the kernel, so it holds for $T_{a,b}$ too.`

**4 (cosmetic, credit; Section 1.3, line 103).** By its abstract [AST26] improves the theorem of [SW]. *Old:* `all $n$ and all $1<p<\infty$; see also \cite{AST26}.` *New:* `all $n$ and all $1<p<\infty$; for the vector of the Riesz transforms it was improved in \cite{AST26}.`

**5 (cosmetic; Section 8.1, line 619).** The line is also used in Section 4 (components of O, end points). *Old:* `We use the order of the line at two places.` *New:* `There are two places where we do not know how to do without the order of the line.`

**6 (cosmetic; Lemma 7.1).** (5.4) and (5.5) belong to a section with 2 < p < ∞, but Section 7.4 uses the lemma for p = 2. *Old:* `with $CK$ in place of $K$.` (end of the lemma) *New:* `with $CK$ in place of $K$, also for $p=2$.`

## 3. Quotations and credits

Opened and compared: Hytönen–Vuorinen (arXiv:1608.07199: Conjecture 4.2, (4.8), (4.10)); Li–Sawyer–Shen–Wick (2612.37913v1: Theorem 1.1, (2.1), (2.6)–(2.8), Theorem 2.1, Lemmas 2.2, 3.1, 3.2, Sections 2.3 and 2.5, Corollary 5.5 with the remarks after it); Li–Shen–Volberg–Wick (2612.32079v1, Section 10); Sawyer (2302.13920v14, Lemma 3); Sawyer–Wick (2211.01920v6, Remark 3); Nazarov–Reznikov–Treil–Volberg (1202.2406, the quoted sentence); the companion paper (Theorems 1.1 to 1.4, Proposition 8.2). All are quoted correctly. The list in Section 1.3 of what is taken from [LSSW] is complete; general kernels occur there only for p = 2, so the claim of novelty is right. All twelve DOIs lead to the works named.
Abstracts only: [AST25], [AST26]. Title only: [SW27]. Not opened: [GCRF], [MZ], [Mu], [Si], [LSSUT], [L], [Hy], [NTV] (used as known facts).

## 4. Sheet (problem.tex, md5 839f04a0…, Theorem 4, proof in brief, credits, open points)

Agrees with the paper: hypotheses, constants, both parts, the case p = 2, credits. No necessary change. If change 4 is made, nothing has to be changed on the sheet: its Section 2 says already that [AST26] improves [SW].

## 5. Formal points

First page and pdfauthor correct; creator and producer empty; the sentence in the acknowledgments is there; no other names of products, no e-mail address; no undefined reference, no overfull box; the numbers of theorems of the companion paper are right.

## 6. Optional improvements

1. *Section 1.3, last paragraph (recommended).* For real-valued k the new step is easy: k has a constant sign for x > y and for x < y, so on R (adjacent to I) one has |T_{a,b}1_I(x)| ≥ c_0∫_I|x−y|^{-1}dσ(y) for small a and large b. As in [Sa, Lemma 3], the tests for two adjacent halves, with the A₁-type property of u and v, then give (7.4) by the dyadic sum of Lemma 2.1, without iteration (I checked this). The iteration is needed if the direction of k turns (complex and vector-valued kernels). The sheet says this for p = 2; the paper could say: `For real-valued $k$, which has a constant sign on each side of the diagonal, this step is close to \cite[Lemma~3]{S26}; the iteration is needed for kernels whose direction turns.`
2. *After Theorem 1.2:* `By \eqref{eq:MZ} the tests without the factors $\one_{I_i}$ on the left characterize the boundedness as well.` This is the form of Conjecture 4.2 of [HV].
3. *Section 1.4:* name the local two-weight Tb theorem for the Hilbert transform (E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, Rev. Mat. Iberoam. 37 (2021), 415–641, doi:10.4171/rmi/1209), which [LSSW] mentions at the same place.

## 7. How the tests were made

Short programs with random finite sums of point masses (up to 17 points, geometric and uniform positions, common atoms): Lemmas 2.1, 2.2 and 7.2, Proposition 4.2, Theorem 1.2 (p = 4, |k| = 1/|x−y| with a turning phase; lower bounds for the test constants), Proposition 8.1 and its new version. They are evidence only; the programs are not kept in the shared folder.
