Curated by Paata Ivanisvili

# Hostile audit A3 of N161: the stronger forms (statements A–E)

22 December 2026. FIRST VERSION (the final version follows).
Statements: `MAIN_READY_A3.txt` (md5 583c93aa373cc8d02fd069b1fa6a9555).
Proofs: `paper/uniform-density-zero-spectrum/main.tex`, audited md5 **f62bc7b28ce7e754944c16a339c26422** (Theorems 1, 2, 3 and Proposition 5.1; Theorem 4, Proposition 7.1 and Corollary 7.2 were checked in `audit_hostile_A2.md` and are not part of this audit).
No `blind_*` file for these statements was opened.

## 1. Verdicts

| Statement | Place in the paper | Verdict |
|---|---|---|
| A: every measurable f with \|{f≠0}\| < ∞ can be changed on a set of measure ≤ δ into F ∈ C_0∩L¹ with D*(spec F) = 0 and a gap (−a,a) | Theorem 1 | **VALID** |
| B: for Schwartz f and every ω(R)→∞: \|spec F∩(x−R,x+R)\| ≤ ω(R) for all x and R ≥ R_0 | Theorem 2 | **VALID** |
| C: without the gap \|F−f\| ≤ δ everywhere; for 1_S values in [−δ,1+δ] | Proposition 5.1 | **VALID** |
| D: Schwartz F with \|spec F∩(x−R,x+R)\| ≤ C(log R)^C | Theorem 3(a) | **VALID**; one word of `MAIN_READY_A3.txt` has to be corrected (F3) |
| E: lower bound c log R in H^s; quotient → ∞ for Schwartz F | Theorem 3(b) | **VALID**; direct consequence of Nazarov's inequality, and so credited |

Together: **VALID WITH FIXES**. No mathematical error was found. The fixes concern one missing reference (F1), one statement that can be made stronger without work (F2) and one word (F3).

## 2. Fixes

**F1 (required, reference).** The section on correction theorems does not mention
P. P. Kargaev, *Nonlocal almost differential operators and interpolation by functions with sparse spectrum*, Mat. Sb. (N.S.) 128(170) (1985), no. 1, 133–142 (Russian); English transl., Math. USSR-Sb. 56 (1987), no. 1, 131–140, doi 10.1070/SM1987v056n01ABEH003028.
I read the English text. Two facts are relevant.
(1) Theorem 2: let A ⊂ ℤ, A = −A, and suppose that for every natural number l there is a natural number N with ℤ∩⋃_{k=1}^{l}[Nk−l, Nk+l] ⊂ A. Then every function g on the circle with an absolutely convergent Fourier series can be changed on an open set of measure < ε into a function of the same class with spectrum in A, with norm at most C(ε)‖g‖.
(2) The proof of his Theorem 1 (Sections 3, 6, 7) gives for every function φ with φ(x)↓0 a function w ≠ 0 with an absolutely convergent Fourier series that vanishes on a set of positive measure and satisfies Σ_{n∈spec w, n≠0} φ(|n|) < ∞. So the number of points of spec w in (−R,R) can grow as slowly as we like.
Both facts are about windows with centre 0. The sets A in (1) contain arbitrarily long intervals, so their uniform density is one, and in the construction for (2) the new part of the spectrum at step j lies in ⋃_{0<|k|≤2l+1}[N_jk−l_j, N_jk+l_j] with l_j→∞. So the novelty of A–D is not affected. But this is the closest predecessor for absolutely convergent series and it has to be cited, in the paper and in one half-sentence on the sheet. Proposed text for the paper, after the sentence on Arutyunyan: "Kargaev \cite{Ka2} proved a similar theorem for functions with an absolutely convergent Fourier series and constructed such functions that vanish on a set of positive measure and whose spectra have arbitrarily few points in $(-R,R)$."

**F2 (recommended).** The abstract ("but none with ω(R)=o(log R)") and the text before Theorem 3 ("it cannot be o(log R)") are weaker than what the paper proves. By the second part of Theorem 3(b) no nonzero Schwartz function that vanishes off a set of finite measure satisfies the estimate with ω(R) = O(log R). Write O(log R) in both places. (The last sentence before Section 1.3, on Sobolev spaces of positive order, is right with o(log R).)

**F3 (statement D in `MAIN_READY_A3.txt`).** "every f with |f(t)|+|f̂(t)| ≤ C exp(−c|t|^{1/2}) can be changed on a set of measure δ into such an F": "such an F" includes that F vanishes off a set of finite measure, and this holds only if f does. Correct: "into a Schwartz function F with this estimate". Theorem 3(a) in the paper is stated correctly.
