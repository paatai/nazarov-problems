Curated by Paata Ivanisvili

# Paper audit 1 of `paper/bergman-angular-mass-sectors` (draft 1, 8 pages)

* Audited file: `main.tex`, md5 `c1936a1077a01b877520b88c93a67100` (the same at the start and at the end); `main.pdf`, md5 `28e4111916fb61016811cd8ad7097484`.
* Time: Monday, December 21, 2026, 23:24 PT to Tuesday, December 22, 2026, 00:50 PT.
* Rules: RULES_PAPERAUDIT4, RULES_PAPER, RULES_PAPER3. The files of the other auditor were not opened. The record `targets/bergman-angular-mass-2/AUDIT.md` and the new text of the sheet N062 appeared during this audit. I read them only after I had checked all proofs of the paper.

## 1. Verdict

**ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 2 MINOR.**

All statements are correct. All proofs in the paper are complete and correct, including the parts that no checker of the target had seen in this form: Section 3, Lemma 2.2, Remark 4.1, and Section 5 at the threshold q = 2+β. The two fixes concern the credit for two special cases of Theorem 2(a) and one sentence of the abstract.

| File in `code_audit1/` | md5 | Content |
|---|---|---|
| `fixes.diff` | 12f732687aa4d17d89695f2aab996e28 | the two fixes m1, m2 |
| `optional_a.diff` | 1d936e31d35cffef26d392c6967c30f1 | optional; needs a second check (Section 6) |
| `optional_b.diff` | 56eb6daa5e18cbd55fc4afba1fdef106 | optional; needs a second check (Section 6) |

## 2. The parts that were to be attacked first

**Lemma 2.1. Proof complete and correct.** The choice of s gives s > 1, s ≥ q and 0 < σ ≤ 1+β. The Schwarz kernel is at most 2/|1−ae^{i(θ−t)}|, and Minkowski's inequality is used in L^s with s > 1. The two lower bounds for |1−ae^{iθ}| are right and give (1−a+|θ|)/(4π). The step from L^s to L^q is Hölder's inequality and is valid for q < 1 too. If φ(0) = 0, then Re φ ≥ 0 forces φ ≡ 0, so the right-hand side makes sense.

**Lemma 2.2. Proof complete and correct.**
* C_2 = 2^{1+β}C_1 does not depend on r. The only loss is 1−r/ρ = (1−r)/(1+r) ≥ (1−r)/2. The exponent −(1+β)+σ is in (−(1+β), 0], so the factor is at most 2^{1+β}.
* G_j ≢ 0, because (2.2) holds for G ≡ 0. The normalization is allowed: Σ_ε is a cone and both sides are homogeneous.
* The left-hand sides are bounded, since ρ−r = (1−r)/2. So j·(mass in the sector) is bounded, and (2.4) and (2.5) follow. The term γ gives G ≢ 0.
* The limit omits Σ_ε and has no zeros. −G takes values in |arg w| ≤ π−ε < π, where the principal power is continuous, and (π−ε)/α = π/2.
* The contradiction uses only γ > 0. So η depends on r, γ, p, β, ε, and C_2 only on p, β, ε.

**(3.1), (3.2) and Lemma 3.1. Proof complete and correct.** Lemma 3.1 is an exact change of variables; periodicity is needed only for the shift x ↦ x+yu. (3.2) uses the bounds of the density for 0 < v ≤ 1 and the factor e^{−2v}. I also tested the identity numerically for three sets of parameters (agreement to 10 digits, `checks.py`).

**Proposition 3.2. Proof complete and correct.**
* 1/V ≤ v ≤ V on 𝔻_ρ, so y_0·v ≤ 1, and M, M_Σ are used only on (0,1].
* The same η serves all (x,y), because η depends only on r and γ. Tonelli's theorem applies, since all integrands are non-negative Borel functions.
* Lower bound: on the half circle cos θ ≤ 0 we have (1−r)/2 ≤ v ≤ 2(1−r). Both bounds are used in the right direction: v^{−1−β} ≥ (2(1−r))^{−1−β}, and M(y_0·v) ≥ M(s_0).
* The order of the choices is not circular: first r (only C_2, C_3, σ), then γ (depends on C(r)), then η(r,γ). Since (1−r)V ≤ 4, C(r) is even bounded.
* f ∈ A^p_β is needed only for M(1) < ∞, that is, to have a meaningful inequality. No normalization of f is used. A constant f satisfies the proposition.

**Remark 4.1 (not covered by the two checks). Proof complete and correct.** The change of variables on ℝ×(0,∞) has the same form without periodicity. The absorption uses M < ∞, which is assumed. For the converse, Re(1−iw) = 1+Im w > 0 gives |arg F| > π−απ/2 = ε. The integral of |1−iw|^{−q}(Im w)^β over ℍ converges exactly for q > 2+β. The remark makes no claim for q = 2+β; the inequality fails there too, see optional_a.

**Section 5, also at q = 2+β. Proof complete and correct.**
* f_r is univalent because |α·arg ζ| < π.
* (5.1): |ω| ≥ 2 gives |1+ω| ≥ |ω|/2, the angle ϑ is less than π/2, and sin ϑ ≤ 2/|ω|. No violation at 16317 random points of the sector.
* (5.2) and Step 3: √2−2/5−1/2 > 1/2. Step 4: |dY/dφ| ≥ √3·t, and the exponent is −1+(1+α)(1+β) = β+α(1+β).
* Step 5 at the threshold: the additional integral is log 4 and I_r → ∞ like log(1/(1−r)). So the quotient tends to 0, but only like 1/log. The numerical values show the same (`checks.py`, part 4: quotient times log(1/(1−r²)) tends to a constant for three triples (p, β, ε)).
* For p ≤ 1/2 the condition in (b) cannot hold, so the statement is empty there, in agreement with the paper.

## 3. The other parts

* **Theorem 2(a) and Theorem 1 (Section 4): correct.** The limit is not constant because f(0) = 0 and because at least 1/4 of the mass is in {|z| ≤ ρ_0}. For functions of infinite norm, monotone convergence is used correctly (weight 1).
* **Consequences in Section 1.2: correct.** "For every ε if and only if β ≥ 2p−2" and "exactly for ε > π(1−(2+β)/(2p))".
* **Proposition 6.1 and Corollary 3: correct.** Case 1 is Fatou's lemma. In Case 2 the distance of the argument of κψ_j from 0 is more than ε almost everywhere on ψ_j^{−1}(S). Only the necessity half of Theorem B is used, as the paper says in effect. The statement with π for the theorem of Ortel and Smith follows as described.
* **Section 1.5:** δ(ε) ≤ ε/π is correct (f(z) = z), but far from the truth for small ε; see Section 6.

## 4. Literature claims

| Claim in the paper | Checked in | Result |
|---|---|---|
| Marshall–Smith: Theorem 1.1; quotation p. 94; conjecture and equivalence pp. 95–96; Huang; some ε < π/2; Example 4.3 | journal version and authors' version | correct, quotation verbatim |
| Ortel–Smith: Theorem 1, constant C, two quotations p. 499 | journal version | correct, verbatim |
| Nazarov–Sodin: quotation, Section 1 | arXiv version | correct, verbatim |
| Pérez-González–Ramos Fernández 2004: question, formula for the angles, range 0 < ε ≤ ε_∞, p. 18; Teorema 1.1, p. 19 | open copy of the journal version | correct; the range agrees with Theorem 2(b) |
| Pérez-González–Ramos Fernández 2009: quotation p. 234; Theorem 1.2 | journal version | correct, verbatim; for t^p the normalization \|f′(0)\| = 1 of that theorem is no restriction |
| Ramos Fernández–Pérez-González 2004: Theorem 1.2, Section 4 | journal version | correct |
| "ε > 83.70°" in [Iva] | `paper/bergman-angular-mass` | correct |
| Hamilton 1969, Krushkal 1969, Reich–Strebel 1974, Huang 1993 | bibliographic records only; papers **not** opened | data correct |

Searches (arXiv, web, the works that cite Marshall–Smith, Ortel–Smith and the paper of 2009) gave no earlier or competing proof.

## 5. Issues (exact texts in `fixes.diff`; every old text occurs exactly once)

**m1 (MINOR, credit).** "For functions that are not univalent, (1.1) was known only for wide sectors" is not the full story, and the sentence on novelty has to be adapted. Known were also:
* for p = 1 and every β > −1: the weighted inequality for all f with f(0) = 0 and for some ε < π/2 depending on β (Pérez-González and Ramos Fernández, Contemp. Math. 404 (2006), as quoted in Castillo and Ramos Fernández 2007, Theorem 5). I saw this quotation only through a search index; the sheet N062 has it as well.
* for every ε, p ≥ 1, β > −1: the functions with |f′(0)| ≥ c‖f‖, with δ depending also on c (Observación 3.2 of the paper of 2004; checked in the source).

Section 1.3, old text:

> For functions that are not univalent, \eqref{e:MS} was known only for wide sectors. Marshall and Smith noted that the theorem of Ortel and Smith gives it for some $\eps<\pi/2$; explicit constants for $\eps>83.70^\circ$ are in \cite{Iva}.

New text:

> For functions that are not univalent, the inequality was known in two cases. The first is that of wide sectors. Marshall and Smith noted that the theorem of Ortel and Smith gives \eqref{e:MS} for some $\eps<\pi/2$ \cite[p.~96]{MS}; explicit constants for $\eps>83.70^\circ$ are in \cite{Iva}. For $p=1$ and every $\beta>-1$ P\'erez-Gonz\'alez and Ramos Fern\'andez proved the inequality of Theorem~\ref{t:weights}(a) for some $\eps<\pi/2$, which depends on $\beta$ (\cite{PR3}, as quoted in \cite[Theorem~5]{CR}). The second case is that of the functions with $f(0)=0$ and $|f'(0)|\ge c\,m(f;\D)^{1/p}$ for a fixed $c>0$. For $p\ge1$ and $\beta>-1$ the inequality holds for them for every $\eps$, with a constant that depends also on $c$ \cite[Observaci\'on~3.2]{PR1}.

Section 1.3, last paragraph, old text:

> As far as we know, Theorem~\ref{t:main}, Theorem~\ref{t:weights}(a) for functions that are not univalent, and Corollary~\ref{c:extremal} are new.

New text:

> As far as we know, Theorem~\ref{t:main}, Theorem~\ref{t:weights}(a) and Corollary~\ref{c:extremal} are new, except for the special cases of Theorem~\ref{t:main} and Theorem~\ref{t:weights}(a) listed above.

(The new sentence also covers what is new for univalent functions, for example 2p−2 ≤ β ≤ 2p−1, which the old one leaves out.) Two items `CR` and `PR3` are added to the bibliography.

**m2 (MINOR, abstract).** The weighted statement in the abstract does not name the class of functions; Theorem 2(a) assumes m(f;𝔻) < ∞. Old text:

> the inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions.

New text:

> the inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds, for all such $f$ with a finite right-hand side, if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions.

**Not counted as issues.** House style, author line, metadata, Acknowledgments, layout and references are in order. The paper claims no more than the sheet. In Section 6 "due to Hamilton and Krushkal" could be made more precise as on the sheet (Krushkal: dilatations of constant modulus); I could not check this in the sources.

**Tests.** `fixes.diff` was made by `make_fixes.py` and applied with `patch -p1` to a fresh copy: 8 pages, no warnings, no undefined references, no overfull boxes. The same holds for each optional diff alone (9 and 12 pages), for each of them together with `fixes.diff`, and for all three together (13 pages; the two orders tested give the same file, md5 `3e1f8e694fb0d176f1a734a1ce9664eb`).

## 6. Optional additions (each needs a second check before it is used)

**optional_a.diff** (one page; complete proofs)
* *A1.* The hypothesis f ∈ A^p_β in Theorem 2(a) can be omitted: under (1.2), if f is holomorphic, f(0) = 0 and m(f;𝔻) = ∞, then the mass in the sector is infinite. For β < 0 monotone convergence does not apply directly; the proof averages the dilation parameter.
* *A2.* In Remark 4.1 the inequality fails also for q = 2+β (functions −(1−iw)^{−s}, s ↓ α). So the inequality in the half-plane holds **if and only if** (1.2) does.

**optional_b.diff** (new Theorem 4, new Section 7, about four pages; complete proof). It partly answers the question that Section 1.5 leaves open. Let δ_*(ε) be the best constant in Theorem 1. Then **c·ε^K ≤ δ_*(ε) ≤ C·ε² for 0 < ε ≤ 1, with absolute constants** (the proof gives K = 37, which is surely not optimal).
* *Upper bound:* f = 1−(1−z)^{−α}, univalent. AUDIT.md of the target has the same order with an explicit constant (24ε²); the present proof is independent of it. Numerically the quotient for this f is about 0.29ε².
* *Lower bound:* a second proof of Theorem 1. Compactness is used only in one lemma, where it gives an absolute constant.
  1. Lemma 7.1: the level curves arg H = θ carry mass (change of variables and Cauchy–Schwarz inequality).
  2. Lemma 7.2: if G takes a value in {0} ∪ Σ_{ε/2} in a disc, then the sector Σ_ε has at least c·ε·R²·sup|G| in the double disc.
  3. Lemma 7.3: if F omits Σ_{ε/2} above a graph with slope η, the means of |F| grow at most like (s/t)^{1−ε/π+2η}, with an absolute factor (harmonic measure of a domain that is almost a half-disc).
  4. Over every boundary point one goes up to the first scale at which F takes a value in {0} ∪ Σ_{ε/2}, and sums over the scales.
* *Points to check first:* the uniformity in ε of Step 1 of Lemma 7.2; part (b) of Lemma 7.3; Case 3 of the last proof (the domain Ω contains only good points; the overlap of the sets Q_I).
* If it is used, `Theorem~\ref{t:size}` should be added to the sentence on novelty, and the abstract may get the sentence "The best constant lies between $c\,\eps^K$ and $C\eps^2$ for $0<\eps\le1$."

`checks_optional.py` contains numerical tests of A2 and of the harmonic measure estimate in Lemma 7.3 (evidence only).

**Stronger form of Corollary 3.** The sheet states that the essential range of κ contains the circle {|w| = k} if κ is not of the form k|φ|/φ. I checked the proof on the sheet: it is complete and correct, and as short as the present Case 2. I recommend this form for the paper. I give no text for it, because AUDIT.md says that the second auditor of the paper has one.

## 7. Notes for the coordinator (outside my files)

* The sheet N062 still has "Literature status: STILL OPEN" next to "solved"; this may be intended.
* If optional_b is confirmed, "What remains open" on the sheet changes: there is a lower bound c·ε^K for all ε ≤ 1.
* `paper/bergman-angular-mass/main.tex` still calls the question open (already listed in AUDIT.md of the target).

## 8. Files

`code_audit1/make_fixes.py`, `fixes.diff`, `make_optional_a.py`, `optional_a.diff`, `make_optional_b.py`, `optional_b.diff`, `checks.py` and `checks_output.txt` (checks of the paper), `checks_optional.py` and `checks_optional_output.txt`. All computations are floating point and serve only as evidence.
