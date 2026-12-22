Curated by Paata Ivanisvili

# Paper audit 2 — `paper/boundary-sign-changes`

- Audited: `main.tex`, draft 1, 19 pages, md5 7c4c39f774c27e509ed90e86f1289b6e (the same at the start and at the end).
- Tuesday 22 December 2026, PT. Start 05:20, final version 05:41.
- `AUDIT_paper_1.md` and `code_audit1/` were not opened. `main.tex` was not edited. No git command that writes was run.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 14 MINOR)

I read the paper line by line twice and derived every step again. All statements are correct as printed, and all proofs are complete. The minor points concern the scope of two sentences (F1, F2), credits (F3–F6), notation (F7–F9), references and constants inside proofs (F10–F13) and one unclear sentence (F14). No step of a proof changes. All replacements are in `code_audit2/fixes.diff` (md5 52bbbf3b3e90b3f4f919db2bd398aa30), tested with `patch -p1`: 19 pages, no warnings, no overfull lines.

## 1. Statements and proofs

| Statement | Checked before (STATUS.md, AUDIT.md of the targets) | This audit |
|---|---|---|
| Theorem 1 (a), (b) | twice | proof complete and correct |
| Theorem 1, last sentence: S(h) ≤ C(d) | no | proof complete and correct (Lemma 2.4 for R in [1/16,1/8], so that the radii R/2^i cover (0,1/8]) |
| Theorem 2 (a), (b) | twice, but by other proofs; closedness of 𝓑(h) and the dependence of C in (a) are not on the sheet | the proof printed here is complete and correct, also for the two additions |
| Theorem 3 | twice, by other proofs | the proof through Proposition 3.9 is complete and correct |
| Corollary 4 | twice | correct; it needs S(h) < ∞ in Theorem 1(b), which is proved |
| Lemmas 2.4, 3.4, 3.7 (proofs written for the paper) | no | complete and correct |
| Lemma 3.6 with Theorem A in the form of Edelen, Naber and Valtorta | no | complete and correct; the hypotheses agree with Theorem 2.20, part U), of arXiv:1612.08052v3 |
| Proposition 3.9, estimate (1.5), Remark 6.1 | once | complete and correct (F13: one range of t is missing in Remark 6.1) |

**Theorems 2 and 3, the points where an error could hide.**
1. *Linear error in Lemma 2.2.* The function is compared with harmonic functions that are odd in {y_d = -a} and in {y_d = a}, a = 2τ. The balls fit: 11/8+a < 3/2, 5/4+a < 13/10 < 11/8. The bounded harmonic functions with discontinuous data are controlled by the maximum principle with an exceptional (d-2)-sphere, as stated in Section 2.1.
2. *Lemma 2.3 (b).* With C_2 ≥ 2^(j+2)C_1K and C_2τ ≤ 1/12 the factors are 13/24 and 6/11, both below 2/3; and (6/11)(13/12) < 1, so the ratio crosses the value 1 only once. Induction in Lemma 2.4: 1/√2-1/48 ≥ 1/4.
3. *Lemma 3.2.* The recursion is used downwards for the part of high degree (from r_0) and upwards for the part of low degree (from r_1). The factor is (2/3)^n = 2^(-αn) in both cases.
4. *Lemma 3.5.* The part of degree m-1 of P(v+x)-Q(x) is (v·∇)P. The form 𝐪 is not zero because m ≥ 2. The two half-spaces agree on the ball B(q+rn_q, r/2). Flatness is needed up to the radius 8r, that is at the scale 4r ≤ R.
5. *Lemma 3.6.* (3.11) for s ≤ 32r uses (3.10) only for radii at most r/2. Both sums are exchanged correctly, because the balls are disjoint: p_j ∈ B(p_i,s) and s > r_i give r_j < s. C_3 depends on d only; κ, κ_0, τ_m are chosen after C_3. This is needed in (3.13).
6. *Lemma 3.7.* The compactness argument uses the hypotheses only at fixed scales. In Step 4 the case w' ∉ W contradicts p ∈ 𝒵 by Lemma 3.4, the case w' ∈ W contradicts r_p ≥ κr.
7. *Proposition 3.8.* The count is C(d)ϱ^(-(d-3))(4ϱ)^(d-2) = C(d)ϱ. The order of the constants κ, κ_0; ϱ(d); δ, τ'; κ_m; τ_m is consistent. The condition κ_m ≤ min(κ_0/8, δ/8, 1/64) gives r ≤ δR in Lemma 3.7 and ϱ_0 ≤ κ_0R in Lemma 3.6.
8. *Proposition 3.9.* R_(j+2) ≤ t_j/4 < t_j/2, so every scale lies in at most two of the intervals. For θ ≡ τ the number of blocks is at most Cτ² times the number of scales. This gives the order τ² in Theorem 3.
9. *Rectifiability.* The bound for e_m on E_(m,r_0) does not depend on the point. The upper density bound follows from Proposition 3.8 at all points of ∂Ω near p_0. Theorem B is Corollary 1.3 of Azzam and Tolsa, with the same normalization of β.

**Corollary 4.** (i) ⇒ (ii), (iii) is Theorem 2(a); (ii) ⇒ (iv) and (iii) ⇒ (iv) are trivial; if (i) fails, Theorem 1(b) gives one example with S(h) ≤ C(d) that violates (iv). So the square Dini condition is necessary and sufficient in the class of moduli with ω(r)/r nonincreasing. The order τ² in Theorem 3 is optimal because in Theorem 1(a) the index is bounded by C(d) for all τ.

**Theorem 1, the construction.**
1. *Constants.* The constants C, c in (5.3)–(5.13) do not depend on b, λ, τ_*, k. In Lemma 5.4 the constant c_1 comes from one fixed function v and does not depend on b; so the choice b, then λ, then τ_* is possible.
2. *Long range.* In Lemma 5.3 the classes (1)–(3) cover all indices. The number of points in class (2) comes from (H4) and (L1) for Γ_j, the amplitude from (H4) twice and (L2). The sum is at most Cλ(1.1³λ^(-2)) = C/λ.
3. *Gain of length.* Opposite to a bump ψ ≥ c_1τσ (comparison with v: on the bump 4τ ≤ 1 is used). Midway ψ ≤ C(b^(-3)+λ^(-1))τσ. The loss from the curvature is at most Cλ^(-3/4)τ_k², by (5.1). For small bumps I computed the first order displacement (`checks.py`, part A): 0.0178τσ opposite to a bump and 0.00004τσ midway, for b = 40.
4. *Slopes do not add up.* f_k = 0 on the support of φ_k; so the supports are disjoint and Lip f ≤ C_B sup τ_k, however many steps there are. This is the reason why the Lipschitz constant can be small.
5. *Later steps.* (5.16) uses one comparison function W for all j ≥ k; its value at y^+ is at most CA because λ ≥ b² (F12).
6. *Part (b).* The set G of scales restores (5.1); (5.19) needs λ ≥ 4. The modulus of ∇f is ω because 4C_Bc_3 ≤ 1 and ω(r)/r is nonincreasing.

## 2. The questions of Gallegos

Text of Section 1.1, "Further questions", of the published paper (the same in arXiv:2201.12307v3): "Is it true that dim_M 𝒮'_Σ(u) ∩ K is at most d-2 for any compact K ⊂ Σ (ε_1 ≡ 1)? What about the (slightly) easier case where Ω is a C¹ domain?" and "Is the set 𝒮'_Σ(u) (d-2)-rectifiable?" Here dim_M is the upper Minkowski dimension, Σ is a part of the boundary of a Lipschitz domain that is a graph with slope τ < τ_0(d), and 𝒮'_Σ(u) is the set 𝒵(h) of the paper.
- The quotation is exact. The definition of 𝒵(h) is the same.
- First question: the answer is no for every bound of the slope. Theorem 1(a) gives Hausdorff dimension, which is stronger. The C¹ case has a positive answer (companion paper, Theorem 5). The paper says so in Section 1.1, but not where it states the answers (F2).
- Second question: the answer is no, also for C¹ domains.
- His questions include equations with Lipschitz coefficients. For a negative answer harmonic functions are enough.
- The questions are still listed as open in his thesis (2025).

## 3. Findings (all MINOR; every old text occurs exactly once, except where noted)

**F1. Section 1.1: scope.** "We find the conditions on the boundary" is more than Theorem 2 and Corollary 4 give: they need a bounded doubling index and concern the modulus of continuity.
- Old: `In this paper we answer the question on the dimension in Lipschitz domains and the question on rectifiability for harmonic functions, and we find the conditions on the boundary under which $\cZ(h)$ has locally finite $(d-2)$-dimensional measure and is rectifiable.`
- New: `In this paper we answer, for harmonic functions, the question on the dimension in Lipschitz domains and the question on rectifiability. For functions with bounded doubling index we also find the condition on the modulus of continuity of the normal under which $\cZ(h)$ has locally finite $(d-2)$-dimensional measure and is rectifiable.`

**F2. Section 1.2: which part of the first question is answered in the negative.** Also one remark: the domains of Theorem 1 are unbounded, but the questions are local.
- Old: `This answers the two questions of Gallegos in the negative. (For $d=2$`
- New: `This answers the two questions of Gallegos in the negative; for $C^1$ domains the answer to the first one is positive, as we said above. The questions are local, and $\Omega$ may be replaced by its intersection with a ball centred at $0$. (For $d=2$`

**F3. Section 1.4: the examples of Kenig and Zhao.** The statement on the modulus holds on a set of infinite measure, not at all points with density zero. Their theorem is for d = 2; higher dimensions are in Remark 1.3 of the published paper (Remarks 1.4 in the arXiv version).
- Old: `Kenig and Zhao \cite[Theorem~1.2]{KZ2} construct a $C^1$ domain in which the set of the boundary points where the density of harmonic measure is zero has infinite $\cH^{d-2}$ measure; at these points`
- New: `Kenig and Zhao \cite[Theorem~1.2, Remark~1.3]{KZ2} construct a $C^1$ domain and a set of boundary points of infinite $\cH^{d-2}$ measure at which the density of harmonic measure is zero; at these points`

**F4. Section 1.4: credit.** That 𝒵(h) behaves better than {∇h = 0} in rough domains is a remark of Gallegos, with an example of Tolsa.
- Old: `By Theorem~\ref{thm:square} the set $\cZ(h)$ behaves better than $\cS(h)$.`
- New: `By Theorem~\ref{thm:square} the set $\cZ(h)$ behaves better than $\cS(h)$. This agrees with a remark of Gallegos \cite[Remark~1.4]{Ga}, who suggests $\cZ(h)$ as a substitute for $\cS(h)$ in Lipschitz domains: there, however small the Lipschitz constant is, $\cS(h)$ can have Hausdorff dimension arbitrarily close to $d-1$, by an example of Tolsa \cite[Section~9]{Ga}. Also in this example $h$ is a Green function.`

**F5. Section 1.4: Cai.** In his theorem ε_1 depends on the domain (its constants r_0 and ε_1 depend on ω, γ, Λ, L, d); so the bound is not an extension of a bound with ε_1(d).
- Old: `Cai \cite{Cai} extended the bound $d-1-\eps_1$ for $\cZ(h)$ to quasiconvex Lipschitz domains.`
- New: `For quasiconvex Lipschitz domains Cai \cite{Cai} proved a bound of the form $d-1-\eps_1$ for the dimension of $\cZ(h)$, where $\eps_1>0$ depends on the domain.`

**F6. Section 1.4: the exponent 2.** The paper quotes square Dini conditions as sufficient conditions only. That the exponent 2 is sharp in these problems is also known (Anderson–Becker–Lesley; Badger–Gill–Rohde–Toro, with a construction of David and Toro).
- Old: `in several geometric problems \cite{ABL,Tor,BGRT}, and they appear for elliptic measures in \cite{FJK}.`
- New: `in several geometric problems \cite{ABL,Tor,BGRT}; for quasicircles and quasispheres the exponent $2$ is best possible, see \cite[Section~1]{BGRT}. Conditions of this kind also appear for elliptic measures \cite{FJK}.`

**F7. Notation.** S(h) (supremum of the index) and 𝒮(h) (singular set) stand next to each other in Section 1. The macro is used in Section 1.4 only.
- Old: `\newcommand{\cS}{\mathcal{S}}`
- New: `\newcommand{\cS}{\operatorname{Sing}}`

**F8. Notation.** τ_1 is the constant of Lemma 2.4, the constant τ_m for m = 1 in Section 3, and a term of the sequence in Section 5. The first one gets a new name. (Lemma 2.4 uses Lemma 2.2, which needs τ_1 ≤ 1/100. This follows from 2^(J+2)C_1Kτ_1 ≤ 1/12, since C_1 ≥ 1 and K ≥ 2^(J+2) ≥ 8; the new text says it explicitly.)
- Old: `$K\ge1$ and $\tau_1>0$, depending only on $d$ and $\Lambda$, such that`
- New: `$K\ge1$ and $\tau^\circ>0$, depending only on $d$ and $\Lambda$, such that`
- Old: `$\Omega$ is $\tau_1$-flat in $B(p,2R)$`
- New: `$\Omega$ is $\tau^\circ$-flat in $B(p,2R)$`
- Old: `there are $J=J(d,\Lambda)\ge1$ and $\tau_1$ with`
- New: `there are $J=J(d,\Lambda)\ge1$ and $\tau^\circ$ with`
- Old: `and let $\tau_1$ be so small that $2^{J+2}C_1K\tau_1\le\frac1{12}$`
- New: `and let $\tau^\circ\le\frac1{100}$ be so small that $2^{J+2}C_1K\tau^\circ\le\frac1{12}$`
- Old: `2^{-J}-C_1K\tau_1\bigr)`
- New: `2^{-J}-C_1K\tau^\circ\bigr)`
- Old (occurs 2 times): `take $J,K,\tau_1$ from Lemma~\ref{l:prop}`
- New: `take $J,K,\tau^\circ$ from Lemma~\ref{l:prop}`
- Old: `\le\min(\tau_1,\tau_*)$`
- New: `\le\min(\tau^\circ,\tau_*)$`
- Old: `\tau_\Lambda=\min(\tau_1,\tau_J^*,\frac1{100})`
- New: `\tau_\Lambda=\min(\tau^\circ,\tau_J^*,\frac1{100})`
- Old: `is at most the number $\tau_1$ of Lemma~\ref{l:prop}`
- New: `is at most the number $\tau^\circ$ of Lemma~\ref{l:prop}`

**F9. Notation.** In Lemma 3.4 α is a coefficient, but α = log_2(3/2) since Lemma 3.2.
- Old: `h_{p',s}=\alpha\,y_d^++w,\qquad\alpha\ne0,\qquad\|w\|\le\eps\,\|\alpha\,y_d^+\|\le C(d)\,\eps\,|\alpha| .`
- New: `h_{p',s}=a\,y_d^++w,\qquad a\ne0,\qquad\|w\|\le\eps\,\|a\,y_d^+\|\le C(d)\,\eps\,|a| .`
- Old: `\le C(d)\,\eps\,|\alpha|<\frac{|\alpha|}5$ if $\eps$ is small, and $h(y)=\alpha Y_d+w(Y)\ne0$`
- New: `\le C(d)\,\eps\,|a|<\frac{|a|}5$ if $\eps$ is small, and $h(y)=aY_d+w(Y)\ne0$`

**F10. Section 4.2, first line.** The statement that is used is the second one of Lemma 4.1.
- Old: `The last statement of Lemma~\ref{l:local} shows that`
- New: `The second statement of Lemma~\ref{l:local} shows that`

**F11. Proof of Proposition 3.8.** The condition on ϱ is not at the end of the proof.
- Old: `a power $\varrho\in(0,\frac1{64})$ of $2$ that depends only on $d$, see the end of the proof;`
- New: `a power $\varrho\in(0,\frac1{64})$ of $2$ with $C_5\varrho\le\frac12$, where $C_5=C_5(d)$ is the constant in \eqref{eq:AT};`
- Old: `With $C_5\varrho\le\frac12$ this gives $A(T)\le2C_6$ and proves the proposition.`
- New: `Since $C_5\varrho\le\frac12$, this gives $A(T)\le2C_6$ and proves the proposition.`

**F12. Sections 5.5 and 5.6.** λ is declared fixed, but then "if λ ≥ b²" and "with λ ≥ 28b" follow.
- Old: `Now $b$ and $\lambda$ are fixed; $\tau_*$ is fixed in the next subsection.`
- New: `Now $b$ and $\lambda$ are fixed, with $\lambda\ge b^2$; $\tau_*$ is fixed in the next subsection.`
- Old: `\le CA$, if $\lambda\ge b^2$.`
- New: `\le CA$, since $\lambda\ge b^2$.`
- Old: `By (L1), with $\lambda\ge28b$, the sum`
- New: `By (L1), since $\lambda\ge b^2\ge28b$, the sum`

**F13. Remark 6.1.** The proof covers t < σ_0 only.
- Old: `Indeed, let $\sigma_{n+1}\le t<\sigma_n$.`
- New: `This is clear for $t\ge\sigma_0$. Let $\sigma_{n+1}\le t<\sigma_n$.`

**F14. Remark 6.2.** "This property" has no clear reference, and for d = 3 the plane is a point.
- Old: `In the examples of \cite{C1}, where the index is unbounded, the set of the points with this property contains a piece of a $(d-3)$-dimensional plane.`
- New: `In the examples of \cite{C1} the index is unbounded at the points of a piece of a $(d-3)$-dimensional plane (at one point if $d=3$).`

## 4. Literature

*Read in the text:* Gallegos (published version: Theorem 1.1, Corollary 1.2, Remark 1.4, Proposition 1.9, further questions, Sections 9 and 10); Kenig–Zhao 2022 (Theorem 1.1), 2023 (Theorem 1.2, Remark 1.3), 2025 (Section 4); Tolsa (Theorem 1.1); McCurdy (Theorem 1.2); Cai (Theorem 1.3 of the arXiv version); Jiang–Wang (Theorems 1.1, 1.5, 1.7, Proposition A.1); Edelen–Naber–Valtorta (Definition 2.1, Remark 2.2, Theorem 2.20); Naber–Valtorta (Theorem 3.4); Azzam–Tolsa (Corollary 1.3); Mattila–Vuorinen (Theorem 4.16); Bishop–Jones (Theorem 1.1); Becker–Pommerenke (Theorem 1); Badger–Gill–Rohde–Toro (Section 1). All statements are quoted correctly, apart from F3 and F5. Adolfsson–Escauriaza: abstract. The companion paper on C¹ domains: Theorem 1, Corollary 4, Theorem 5 and Corollary 6 are quoted correctly; Remark 6.2 agrees with its remark on the points with unbounded index. Its open question on the modulus C/log(1/r) is consistent with Section 1.6.
*Not opened:* Lin 1991, Kukavica–Nyström, Anderson–Becker–Lesley, Toro, Fabes–Jerison–Kenig. The statements agree with what the papers above say about them.
*Bibliographic data:* all 21 entries with a journal or arXiv number were compared with Crossref or arXiv; no error. Theorem numbers of Azzam–Tolsa, Naber–Valtorta and Kenig–Zhao 2025 were compared with the arXiv versions only.
*Search for earlier work (22 December 2026):* ten arXiv queries sorted by date, three web searches, the 2026 survey of boundary unique continuation in La Matematica. No paper treats the size of 𝒵(h) under a square Dini condition, and none answers the two questions. "As far as we know, all these results are new" is fair.

## 5. House rules and layout

Author line, pdfauthor, Acknowledgments sentence: as required. No names, tools or addresses elsewhere. 19 pages, no warnings, no overfull or underfull lines, no unused bibliography entries, no undefined symbols. The statements that go beyond the sheet N099 are those of STATUS.md, "Deviations", items 5 and 6; all have complete proofs, see Section 1.

## 6. Sheet N099

No correction is necessary. Optional: Proposition 3.9 with (1.5), one covering estimate for all C¹ domains with bounded index, has now been checked by a second and a third reader (the writer of the paper and this audit); it could be added to the sheet.

`code_audit2/checks.py`, `checks.txt`: numerical checks; evidence only.
