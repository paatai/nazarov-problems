# Blind reconstruction S (level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level: 1. Black boxes (all unmarked in `paper/reflectionless-products/main.tex`, version 16): definitions of §1.2,
Remark `rem:dilation` (translations preserve k-reflectionlessness), Theorem `thm:K`, Corollary `cor:H1all` (first statement, unmarked:
every k-reflectionless measure satisfies (H1)), Lemma `lem:pointwise`, Lemma `lem:kernelG`, Lemma `lem:symbol`(b),(d).
No marked (†/‡) statement and no numerical statement is used.
Files not opened: constructor_S.md, code_S/, audit_hostile_S.md, AUDIT.md, NOTE.md, STATE.md, nor anything else on the nineteenth pass.
(constructor_R.md / blind_reconstruction_R.md were not needed and not opened.)

## Verdicts
- **R1: PROVED WITH CORRECTION.** The hypothesis ν ≠ 0 must be added: ν = 0 is k-reflectionless, supported in [0,∞), has N ≡ 0 = o(R^{1+σ}),
  and is not a single atom. For ν ≠ 0 the statement is proved below (it follows from R2).
- **R2: PROVED WITH CORRECTION.** Same correction (ν = 0 has N ≡ 0 and is not a single atom). For ν ≠ 0 proved below.

Corrected statements. Let 0<β<1, σ=β/2, κ=1+σ, ν ≠ 0 k-reflectionless with supp ν ⊂ [0,∞), N(R)=ν([0,R]).
- (R2') If N(R)=O(R^κ) and ν is not a single atom, then liminf_{R→∞} N(R)/R^κ > 0, i.e. N(R) ≥ cR^κ for some c>0 and all large R.
- (R1') If N(R)=o(R^κ), then ν is a single atom. (Proof: o ⇒ O and liminf N/R^κ = 0, so (R2') excludes "not a single atom".)

## Proof of (R2')

Assume ν ≠ 0 is not a single atom, N(R) ≤ C₀R^κ for R ≥ R₀, and, for contradiction, liminf N(R)/R^κ = 0:
there are R_n → ∞ with δ_n := N(R_n)/R_n^κ → 0. Put α = κ − β = 1 − σ ∈ (1/2,1) and γ = 1 − α = σ > 0.

### Step 0. Translates and the constant c₁(a).
For a ≥ 1 let ν_a be the translate, ν_a(A)=ν(A−a). By Remark `rem:dilation` it is k-reflectionless; supp ν_a ⊂ [a,∞) ⊂ [1,∞);
N_a(R):=ν_a([0,R])=ν([0,R−a]) ≤ N(R). By Corollary `cor:H1all` (first statement) ν_a satisfies (H1), and by Lemma `lem:pointwise`
there are c₀(a) and a ν_a-null set outside which every point is admissible and W_{ν_a}=c₀(a).

For admissible t ≥ 1 put V_a(t)=∫[k(t−τ)+τ^{−β}]dν_a(τ). Absolute convergence: on τ ≤ 2t, τ^{−β} ≤ 1, ν_a([1,2t])<∞,
|k(t−τ)| ≤ 1 for |t−τ| ≥ 1 and ∫_{|τ−t|<1}|k(t−τ)|dν_a<∞ (admissibility); on τ>2t, |k(t−τ)+τ^{−β}|=(τ−t)^{−β}−τ^{−β} ≤ βt(τ−t)^{−1−β}
≤ β2^{1+β}tτ^{−1−β}, integrable by restricted growth. Since −k(−τ)=τ^{−β} for τ>1 and ν_a lives on [1,∞),
V_a = W_{ν_a} + ν_a({1}); hence V_a = c₁(a) := c₀(a)+ν_a({1}) ν_a-a.e.

Writing τ=u+a, V_a(s+a)=∫[k(s−u)+(u+a)^{−β}]dν(u) for s admissible for ν. For a,b ≥ 1 the difference
V_a(s+a)−V_b(s+b)=∫[(u+a)^{−β}−(u+b)^{−β}]dν(u) converges absolutely (|·| ≤ β|a−b|(u+1)^{−1−β}, restricted growth).
Fixing (countably many) a and one s outside the union of the exceptional ν-null sets (possible since ν ≠ 0):
  c₁(a) = c₁(1) − ∫[(u+1)^{−β} − (u+a)^{−β}]dν(u).
The integrand is ≥ 0 and increases to (u+1)^{−β} as a ↑ ∞; by monotone convergence the integral tends to ∫(u+1)^{−β}dν(u)
≥ 2^{−β}∫_{[1,∞)}u^{−β}dν(u) = ∞, the last by Theorem `thm:K` (ν ≠ 0 not a single atom ⇒ ∫_{[1,∞)}τ^{−β}dν = ∞).
So c₁(a) → −∞ along a ↑ ∞ (integers). **Fix a ≥ 1 with c₁ := c₁(a) < 0** and write ν for ν_a, N for N_a from now on
(the hypotheses N ≤ C₀R^κ for large R and N(R_n) ≤ δ_nR_n^κ persist, since N_a ≤ N).

### Step 1. Logarithmic variables.
Let ρ be the image of τ^{−κ}dν(τ) under τ ↦ log τ (a locally finite measure on [0,∞); ρ-null ⇔ ν-null preimage).
Let 𝒢(u)=e^{−αu}[1+k(e^u−1)]. With t=e^x, τ=e^y: k(t−τ)+τ^{−β}=e^{−βy}[1+k(e^{x−y}−1)], so
V(e^x)=e^{αx}∫𝒢(x−y)dρ(y) and ∫|k(t−τ)+τ^{−β}|dν(τ)=e^{αx}∫|𝒢(x−y)|dρ(y). Hence
  (★) ∫𝒢(x−y)dρ(y) = c₁e^{−αx} for ρ-a.e. x ≥ 0.
Bounds on ρ: ρ([x,x+1]) ≤ e^{−κx}N(e^{x+1}); so B := sup_{x≥0} ρ([x,x+1]) < ∞ (O-growth). Moreover, if x+1 ≤ log R_n then
ρ([x,x+1]) ≤ e^{−κx}N(R_n) = δ_n e^{κ(log R_n − x)}.
Integrability: ∫_{[0,L]}∫|𝒢(x−y)|dρ(y)dρ(x)=∫_{[1,e^L]}t^{−α−κ}∫|k(t−τ)+τ^{−β}|dν(τ)dν(t)<∞, by (H1) on [1,2e^L]², finiteness of
ν on bounded sets, and the bound β2^{1+β}e^Lτ^{−1−β} for τ>2e^L. So Fubini applies below.

### Step 2. The window identity.
Let ρ_L=ρ|_{[0,L]}. Integrating (★) against ρ_L and splitting y ∈ [0,L] ∪ (L,∞):
  c₁J_L = Main_L + E_L,
  J_L := ∫_{[0,L]}e^{−αx}dρ(x) = ∫_{[1,e^L]} t^{−α−κ}dν(t) = ∫_{[1,e^L]} t^{−2}dν(t)   (α+κ=2),
  Main_L := ∫∫𝒢(x−y)dρ_L(y)dρ_L(x) = ∫∫𝒢_e(x−y)dρ_L dρ_L   (swap x,y; 𝒢_e(u)=½(𝒢(u)+𝒢(−u))),
  E_L := ∫_{[0,L]}∫_{(L,∞)}𝒢(x−y)dρ(y)dρ(x).
J_L is nondecreasing, and J_L ≥ J_{L₀} > 0 for L ≥ L₀ (ν ≠ 0). (Atoms: 𝒢(0)=𝒢_e(0)=1 since k(0)=0; the diagonal is included consistently.)

### Step 3. Main_L ≥ 0 at the critical exponent.
κ=1+σ ∈ (β,1+β), so Lemma `lem:kernelG` applies: 𝒢 ∈ L¹, 𝒢̂(ξ)=𝓑(κ+iξ), 𝒢_e continuous with exponential decay, 𝒢_e(0)=1.
Since 𝒢 is real, 𝒢̂_e(ξ)=Re 𝓑(1+σ+iξ). By Lemma `lem:symbol`(b) 𝓑(1+σ)=0 and by (d) Re𝓑(1+σ+iξ)>0 for ξ≠0; so 𝒢̂_e ≥ 0.
Then ∫𝒢̂_e(ξ)e^{−εξ²}dξ = ∫𝒢_e(u)(π/ε)^{1/2}e^{−u²/(4ε)}du → 2π𝒢_e(0)=2π, and by monotone convergence 𝒢̂_e ∈ L¹; Fourier inversion
holds at every u (both sides continuous), and by Fubini (ρ_L finite)
  Main_L = (2π)^{−1}∫𝒢̂_e(ξ)|ρ̂_L(ξ)|²dξ ≥ 0.
(Only nonnegativity is used; the loss of coercivity at ξ=0 is irrelevant.)
Consequently c₁J_L ≥ E_L ≥ −|E_L|, i.e.
  (♦) |E_L| ≥ |c₁| J_L ≥ |c₁| J_{L₀} > 0 for every L ≥ L₀.

### Step 4. |E_L| is small at scales where N/R^κ is small.
Kernel bounds for u<0: 𝒢(u)=e^{α|u|}[1−(1−e^{−|u|})^{−β}] ≤ 0; for u ≤ −1, with v=e^{−|u|} ≤ e^{−1},
(1−v)^{−β}−1 ≤ β(1−e^{−1})^{−1−β}v, so |𝒢(u)| ≤ C₃e^{−γ|u|}; for −1 ≤ u<0, 1−e^{u} ≥ |u|e^{−1}, so |𝒢(u)| ≤ C₃|u|^{−β}.

Take n large and L ∈ [log R_n − 2, log R_n − 1] (to be chosen). Split E_L:
(i) pairs with y−x ≥ 1. Blocks X_i=(L−i−1,L−i]∩[0,L], Y_j=(L+j,L+j+1], i,j ≥ 0; on X_i×Y_j, y−x ≥ i+j, so
|E_L^{(i)}| ≤ C₃ Σ_{i,j≥0} ρ(X_i)ρ(Y_j)e^{−γ(i+j)} ≤ C₃ (B/(1−e^{−γ})) Φ(δ_n),
Φ(δ) := Σ_{i≥0} min(B, δe^{κ(i+3)}) e^{−γi},
because X_i ⊂ [log R_n − i − 3, log R_n − i − 1] is covered by two unit intervals [x,x+1] with x+1 ≤ log R_n and
x ≥ log R_n − i − 3, each of ρ-mass ≤ min(B, δ_n e^{κ(i+3)}) (constant 2 absorbed into C₃). By dominated convergence Φ(δ) → 0 as δ → 0.
(ii) pairs with 0<y−x<1: |E_L^{(ii)}| ≤ C₃N_L, N_L := ∫∫_{x ≤ L < y < x+1}(y−x)^{−β}dρ(y)dρ(x). L ↦ N_L is measurable (Tonelli), and
∫_{log R_n−2}^{log R_n−1} N_L dL ≤ ∫∫_{x∈[log R_n−3, log R_n−1], x<y<x+1}(y−x)^{1−β}dρ(y)dρ(x) ≤ B·ρ([log R_n−3, log R_n−1]) ≤ 2Bδ_ne^{3κ},
since the set of L with x ≤ L < y has length y−x and meets [log R_n−2, log R_n−1] only if x ∈ [log R_n−3, log R_n−1].
Choose L = L_n in that unit interval with N_{L_n} ≤ 2Bδ_ne^{3κ} (possible: the average is at most this).

Hence |E_{L_n}| ≤ C₃B[Φ(δ_n)/(1−e^{−γ}) + 2e^{3κ}δ_n] → 0, while L_n ≥ log R_n − 2 → ∞, so (♦) gives |E_{L_n}| ≥ |c₁|J_{L₀} > 0
for large n. Contradiction. Hence liminf N(R)/R^κ > 0 for the translate, and since N_a(R)=ν([0,R−a]) and (R−a)^κ ~ R^κ,
also for the original ν. ∎ (R2')

### Proof of (R1')
If N(R)=o(R^κ) then N(R)=O(R^κ) and liminf N(R)/R^κ = 0; if ν (≠0) were not a single atom, (R2') would give
liminf N(R)/R^κ > 0. So ν is a single atom. ∎

## Remarks / checks
- Where the hypotheses enter: O-growth gives B<∞ (needed for the right blocks and Φ); smallness of N(R_n)/R_n^κ at one scale makes the
  left blocks below log R_n small in the e^{−γi}-weighted sum (the weight decays at rate γ=σ, slower than the growth rate κ of the
  bound δe^{κ(i+3)}, which is why min(B,·) and dominated convergence are used rather than a geometric sum).
- Theorem K is what makes c₁(a) → −∞: it is the only place where "not a single atom" enters. For a single atom wδ_p,
  ∫τ^{−β}dν<∞ and c₁(a) stays bounded; indeed (★) is consistent then.
- Sanity: for ν=t_+^σdt (N ~ R^κ/κ, not o), c₁(a)=a^{1−σ}∫_0^∞[(v+1)^{−β}−v^{−β}]v^σdv<0 and ρ ≈ Lebesgue, so B<∞ but
  δ_n ↛ 0; E_L ≈ c₁J_L, no contradiction. For the measures of Theorem L (κ_L>1+σ), B=∞. So the argument breaks exactly where it must.
- The argument does not need the two-sided bounds, regular variation, coercivity of 𝒢̂_e at 0, nor any marked statement.
- Comparison with the written proof: not possible at level 1 (written proof not opened).
