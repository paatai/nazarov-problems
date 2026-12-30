Curated by Paata Ivanisvili

# N058 paper audit, auditor 2: "From a square function to singular integrals: averages with cancellation in place of energies"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 4 minor, 5 cosmetic. All proofs were read line by line and the key steps derived again.
md5 of main.tex: 1c992c659ecf0761087f0bf0b2aa7ec9. Started: Tue Dec 29 11:41:32 PM PST 2026. Finished: Tue Dec 29 11:59:23 PM PST 2026.

## Statements
| Statement | Result |
|---|---|
| Theorem 1.1 | VALID (constant independent of Λ) |
| Theorem 1.2, s > 1 | VALID WITH FIX (Issue 4: one missing sentence) |
| Theorem 1.2, s <= 1 | VALID |
| Corollary 1.3 | VALID WITH FIX (Issue 2: uniformity in (ii) => (iii)) |
| Theorem 1.4 | VALID, s non-integer and s integer |
| Proposition 1.5 | VALID |
| Lemmas 2.1, 2.2, 3.1; 4.1, 4.2, 4.3; Proposition 5.1 | VALID |
| Lemmas 6.1, 6.2, 6.4 | VALID |
| Lemma 6.3 | VALID (cosmetic Issue 9) |
| Lemmas 7.1, 7.2, 7.4; Propositions 7.3, 7.5, 7.6 | VALID |
| Proposition 8.1 | VALID |
| Lemma 9.1, Lemma 9.3, Lemma 10.1 | VALID |
| Remark 9.2 | VALID: [SFR] needs only a bounded φ >= 0 with bounded support and φ >= 1 on [0,1); φ_1 is not monotone (0.215 at 0, 0.298 at 0.99, numerically), but a multiple of it qualifies |
| Section 1, comparison with the literature | correct up to Issues 1, 2, 3, 5 |

## Issues
**1 (minor, credit; line 138).** "As far as we know the following is new: ... Theorem 1.1 for integers s" claims too much. For 1 < s < d and positive (s,d), integers included, [SFR, Lemma 7.2] and the bound of its right side in the proof of [SFR, Theorem 1.5] give (1.5) with the additional term Λ^2ν(R^d), if N is large: write k(ϱω) = Σ k_{lm}(ϱ)Y_{lm}(ω), ζ_{lm}(a) = ∫_0^{e^a} k_{lm}(ϱ)ϱ^{s-1}dϱ (zero for a >= 0, O(e^{sa}) for a < 0), cut ζ_{lm} into pieces of unit length and expand them in Fourier series; then let δ -> 0. Replace "Theorem~\ref{thm:first} for integers $s$;" by
```latex
Theorem~\ref{thm:first} for integers $s$ (for $s>1$ and the pairs covered by \cite{SFR}, the inequality \eqref{eq:first} with the additional term $\Lambda^2\nu(\R^d)$ on the right side, and for large $N$, follows from \cite[Lemma~7.2 and the proof of Theorem~1.5]{SFR} by an expansion of $k\in\cA$ in spherical harmonics);
```
**2 (minor; line 89).** (ii) says that every single operator is bounded; the argument with random signs needs one bound for all signs. Neither [JNT18, Section 1.4] nor [SFD] says why. Insert after "\cite{MP95}.":
```latex
(In (ii) no uniform bound is assumed. By the closed graph theorem for the map $\psi\mapsto(T_{K_\psi,\delta})_{\delta>0}$, $K_\psi(x)=\psi(|x|)x|x|^{-s-1}$, from the Fr\'echet space of the functions $\psi$ in (ii) to the bounded families of operators on $L^2(\mu)$, the norms are at most $C_\mu\max_{k\le k_\mu}\sup_{t>0}t^k|\psi^{(k)}(t)|$; so they are bounded uniformly in the signs.)
```
**3 (minor; lines 74 and 154).** [JNT18] assumes $d\ge2$ throughout; this paper allows $d=1$. Write "Jaye, Nazarov and Tolsa \cite[Theorem~1.3]{JNT18} proved, for $d\ge2$, that the following conditions are equivalent if $\mu$ has no atoms." and "is then contained, for $d\ge2$, in \cite[Theorem~3.1]{JNT18}".

**4 (minor; line 894, proof of Theorem 1.2 for s > 1).** The infinite sums over $t_j,t_k\ge\delta$ are taken out of the integral over $\nu^3$ without a reason. Insert after "where $\varkappa_j(v)=\chi_0(v)\psi_{ni}(t_jv)$.":
```latex
The sums may be taken out of the integral, because by growth and since $\nu$ is finite $\sum_{t_j\ge\delta}\int\chi_0(\frac p{t_j})\,p^{-s}\,d\nu(y)\le C\sum_{t_j\ge\delta}\min\bigl(\Lambda,t_j^{-s}\nu(\R^d)\bigr)<\infty$ uniformly in $x$.
```

**5 (cosmetic; line 169).** The source does not contain the words in quotation marks; its Section 11 is called "The cylinder blow-up argument". Replace ``` ``cylindrical blow-up'' in ``` by ``` ``cylinder blow-up argument'' in ```.

**6 (cosmetic; line 992).** The PDF bookmark of Section 10 says "Proposition 1.4"; it is Proposition 1.5. Replace `\texorpdfstring{\ref{prop:compare}}{1.4}` by `\texorpdfstring{\ref{prop:compare}}{1.5}`.

**7 (cosmetic; lines 1063-1064, 20, 21, 40).** Left over from version 1: \cite{Kal17} does not occur, and `\E`, `\P`, `\spann` are never used. Delete the entry and the three macros. (STATUS.md: 19 references instead of 20.)

**8 (cosmetic; line 994).** Lemma 10.1 uses the argument of Lemma 3.1. Replace the first sentence by "Apart from the argument in the proof of Lemma~\ref{lem:limit}(a), this section is independent of Sections~\ref{s:zoom}--\ref{s:plane} and \ref{s:onescale}--\ref{s:small}."

**9 (cosmetic; line 575, Lemma 6.3).** The step from the pairs with |P^⊥y|, |P^⊥z| <= 1 to λ_j ⊗ λ_j is not mentioned. Replace "So $\iint_{V\times V}\cG\,d\lambda_j\,d\lambda_j=o(\alpha_j)$." by "The factors $\zeta$ in $\lambda_j$ concern only pairs with $|P^\perp y|>1$ or $|P^\perp z|>1$ and cost again $O(\alpha_j^2)$. So $\iint_{V\times V}\cG\,d\lambda_j\,d\lambda_j=o(\alpha_j)$."

## Optional improvements
1. Line 138: Theorem 1.2 for non-integer s follows from known results only together with (1.10), which is proved here; add "and \eqref{eq:cmp2}".
2. Remark 9.2: add "(in \cite{SFR} only $\ph\ge0$, bounded with bounded support, and $\ph\ge1$ on $[0,1)$ is assumed)", since φ_1 increases on [0,1].

## Answers to the list in STATUS.md
(1) (3.1) and the absorption: correct. (2) Nothing in (3.3)-(3.6), (6.2), (6.6), Lemma 6.4 depends on j or i where it must not. (3) Lemma 9.1 and R -> ∞: correct, also for 2s < 1. (4) Absolute convergence in Propositions 7.6, 8.1: correct; only the last step of the proof of Theorem 1.2 lacked a sentence (Issue 4). (5) The factor of Θ_j in (6.11) is Cη^N with C independent of η: correct. (6) Section 10: correct, also for k = 0. (7) Issues 1, 2, 3, 5.

## Formal points and scope
First page, pdfauthor, acknowledgments sentence, no e-mail addresses, no undefined references: ok; 22 pages. I could not compile (no LaTeX on this machine).
Sheet (`integration/n058/final`, problem.tex md5 44b4f74f31e78e51b3f95718d375dfe7): only the status lines, Theorem 5 and its comments were read; they agree with the paper (the sheet states (E) with the extra term and says that it can be omitted).
Sources opened: [JNT18], [CPT16], [Tol17], [GS19] (arXiv sources, relevant parts), [Tol05] (Theorem 4, (a) <=> (c): the form used in Corollary 1.3), [SFD], [SFR]. Abstract only: [DT26], [JNRT20], [JN19]. Not opened: [MPV05], [DS91], [MP95], [NTV97], [NTV03], [Tol01], [Tol04], [Mat95], [SW71].
I did not open `n058_AUDIT_paper_1.md`, nor the audits and blind reconstructions of the target. Programs (checks only): exact brackets and identity (7.6), (7.7), the constant 12R, the Abel formula of Remark 9.2, symbol bounds for random signs.

---
# Working log

(Equation numbers here and above were compared with the numbering computed from main.tex.)


The folder `paper/square-function-sio-averages` is NOT on the branch named in the task (tip 2fa3287e9, fetched 29 December, 23:41 PT). I read the copy with the same md5 1c992c659ecf0761087f0bf0b2aa7ec9 in `integration/n058/paper/square-function-sio-averages/` of the shared folder.

## Log and derivations

### Sections 7 and 8 (saved 23:47 PT)
- (7.3), Lemma 7.1: scaling, radial cancellation, Markov for P_l, sup over (a_m), disjoint intervals [e^{A_1}t_i, 2e^{A_1}t_i]: ok.
- X, Y, Z, H_x, H_y, H_z, divergences, (7.4), 16 area^2, (7.5): derived by hand; brackets, area and (7.6) for the three pairs (-H_x,-H_y), (H_x,-H_z), (H_y,H_z) also checked exactly by program on polynomials (s = 7/3); (7.7) checked numerically.
- Lemma 7.2: independent proof with w = u - v, wu = (u+1)w: both sides of the auxiliary identity are (2u+1)^2 w - 4(u+1)w^2. The intermediate formulas in the text are right.
- Prop. 7.3: signs λ = -E_s^2, right ideal, 2H_x = ...: ok.
- Lemma 7.4: Jacobian 8e^{6ϱ}, m_s, div(aH) = Ha, both formulas for k, smoothness at ±1 (needs s > 1), factor 1/4, moments of -η_0' and η_1': ok.
- Prop. 7.5: 1 - 4E_s^2 acts as 1 - ∂_ϱ^2: ok.
- Prop. 7.6 (no cut-off of scales): η-integral and ν^3: dominated by (7.10) uniformly in η; reindexing for fixed η; sum over i >= -i_0 for fixed j: Σ_i C(A_2 2^{1-i})^s Λ^2ν(R^d) < ∞; l, α, β: absolutely convergent; {r = 0} has ν^3 measure 0. Decay in l comes only from g_{ijl}, growth (1+l)^{4N+2d} is beaten: ok.
- Prop. 8.1: supports for m <= 4 (q >= 2^{-5}) and m >= 5 (q <= t_j/16, p ∈ (7/16,33/16)t_j); (8.2); dm_s = c_s(pq)^s(...)da db dγ; (8.3); β_i - β_{i+1} = ζ_0'(log p/t_i) with ζ_0(u) = -∫_u^{u+log 2}β; the four parts; I_0 = I_1 = 0 in (2), (4), (5): all recomputed, ok.
- Proof of Theorem 1.2, s > 1: φ, (8.4) with 4^sΛ, sign for odd K, D_n^{-1}Σ, powers n^{-4a}: ok.

### Sections 9 and 10 (saved 23:48 PT)
- (9.1), Lemma 9.1: |[h-t,h+t] ∩ [-R,R]| <= 2min(t,R); ‖k̄‖ <= 2; dϱ dv = r dr dγ gives r^{s'-1}(cos γ)^{s-1}, integrable since s > 0; A' <= 2A for t < R-|h|; 4·2R·E = 8R E; ∫(4log(R/(R-|h|))+2)dh = 12R: ok.
- K' is odd, C^M (g vanishes near ±1), c K' ∈ K(s',M): ok. The ball condition |(u,v)| > δ: three cases of |u|: ok. For |x-y| >= R-|h| both kernels are bounded by C|x-y|^{-s} and vanish for |x-y| <= δ/√2, resp. δ: ok. Squaring gives ν(R^d)^2·ν(R^d) and the mean of max(τ,δ/2)^{-2s}, which tends to 0 for every s > 0: ok. Constants independent of R and δ.
- Lemma 9.3: all steps, B_k ⊂ B(x_∞, 2.5ρ_k), product > 0: ok. Case N = 0 gives μ = 0: ok.
- Corollary 1.3: ok up to the T1 theorem (quotation checked below).
- Lemma 10.1: C_0, difference 2^s ν(B(0,1)), homogeneity, D <= 1/n because β <= 1, upper semicontinuity on B(0,1), (10.1), k_y supported in U_2 ⊂ B(y,4), ν = cH^k on W ∩ U_2 (also k = 0), k = s from θ constant; for integer s Gram matrix of T_{a,n} -> 1: ok. Prop. 1.5: scaling t^sA_ν(x+ty,ρt), third term by Lemma 2.2: ok.

### Sections 2 to 6 (saved 23:52 PT)
- Lemma 2.1, 2.2: scalings, g = -sφ - |u|φ', (2.2), compactness in (e): ok.
- (3.1): factor log 2 (1 + Σ2^{-l}) = 3 log 2; i < 0: W(δ) + |i|log 2 Λ^2ν(R^d); absorption first for δ > 0, then W(0) < ∞ by monotone convergence, then δ = 0: ok, C independent of Λ.
- (3.2)-(3.6): invariances, A(y,τ) <= C A(y,τ') for τ'/τ ∈ [1,4], exponents 3/2 and 5/2; nothing depends on j: ok. Lemma 3.1(c): Σ(1+|i|)^{3-5} < ∞, exponent 7/2 <= 4: ok.
- Lemma 4.1: signs of ∇I, D^2I, (4.1); (4.2) with factor 3^k; bootstrap for g; G > 0; k = 0: ok. Lemma 4.2: also m = 0: ok. Lemma 4.3: ok.
- Prop. 5.1: ok (0 need not lie in supp ν; (P1) covers it).
- (6.2): Cauchy-Schwarz gives (1+i+m)^5, stated with 6; factor 2^i from the ball B(0,2^i); ratio of masses -> 2^s, so j >= j(i), independent of m: ok. (6.6): 2^{2i}·2^i, the constant is the one of (6.4) for i = 0 applied to ν'_j: ok.
- Lemma 6.1: (6.7) by successive integration; |v_l·T| <= |PT|; (6.2) with i+e contains the scale 2^{i+e+2}: ok.
- Lemma 6.2: (6.9) η^N·η^{-2}α_j^2; y_b chosen for c_j, not for q; supports B(y,3η), B(0,8); ‖m_b‖ <= Cη^{N+s}; change of the plane y+V -> V: C|P^⊥y|(η^{N-1+s} + η^{N+s}); sum over b <= Cη^{N-1}(1+log 1/η)^3α_j; coefficient of Θ_j is Cη^N with C independent of η, so it can be absorbed: ok.
- Lemma 6.3: antisymmetry, (6.13), ∬G = 0, F_j⊗F_j(G) = O(1), G_1 = Φ_w * div Ψ: ok (one omitted half-sentence, Issue list).
- Lemma 6.4: min(1,x^2) <= x; dist to a graph >= |·|/√2; D^2h = O((1+i)^3 2^{-i/2}): 2^{3i/2} against 2^{2i}, constants independent of i: ok. Step 3: ok.
- Section 6.6: k_j -> k in C^{N-1}, Lemma 6.2(b) for a multiple of k_j - k_j^η, derivative at τ = 0 of ∫_V k(w+τLw)dw = 0: ok.

### Quoted sources (first part saved 23:53 PT)
- [JNT18] (arXiv source opened): the sentence on p. 6 is verbatim; Theorems 1.1, 1.2, 1.3, 3.1, 3.2, Lemmas 4.2-4.4, Sections 1.4, 8, 11 are what the paper says; the remark on (ii) (ψ smooth on [0,∞) there) and on the missing growth condition in (iv) is right. Not the same: the source fixes d >= 2; the title of Section 11 is "The cylinder blow-up argument", the words "cylindrical blow-up" do not occur.
- [Kal17] is in the bibliography but is never cited.
