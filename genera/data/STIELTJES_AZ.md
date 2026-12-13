# AZ(n) is a Stieltjes moment sequence (positivity theorem)

Session «Общая теорема», 2026-12-12. Idea of positivity via reversibility: coord/gemini_log/20261212T2200Z_web_six_directions.md, item 2.
Status:
- Theorem 1 and Corollaries 2–4: PROVED here, given Theorem H (H6, review 5 pending). Proposition 0 is unconditional.
- VERIFIED: stieltjes_check.py (exact integers).

## Setting
Half-line SSEP on {1,2,…} with bulk rate 1 and a reservoir at site 1 with injection α = 1 and extraction γ = 1
(c = 2, ρ_a = 1/2), empty start. N_t is the number of particles at time t. Theorem C(1)/H of the unified paper,
together with Sym-E, gives

    n! [tⁿ] P(N_t = 0) = χ(T_n^sym, corank 0) = (−1)ⁿ AZ(n).                                        (H)

Only α = γ = 1 gives AZ. For α + γ = 2 with α ≠ γ the moments carry the factor (2ρ_a)^k.

**The graph 𝒢.** Its vertices are the finite subsets η ⊂ {1,2,…}. η ~ ζ if they differ by one particle hopping to an
adjacent empty site, or by adding/removing a particle at site 1. Every vertex has finite degree deg η ≤ 2|η| + 1,
and deg ∅ = 1. Let L = D − A be its combinatorial Laplacian, acting on finitely supported functions c_c(𝒢).
At α = γ = 1 the generator of the process is exactly Q = −L.

## Proposition 0 (unconditional)
t ↦ p(t) := P_∅(N_t = 0) is C^∞ on [0, ∞), and p^{(n)}(0+) = Qⁿ(∅,∅) = (−1)ⁿ (Lⁿ)_{∅∅}.

*Proof.*
- Starting from ∅, the configuration stays finite. In the graphical construction the rightmost occupied site
  exceeds r only if a chain of r bond clocks rang in order: probability ≤ (Ct)^r/r!. So there is no explosion,
  and P_t is the minimal solution for the locally finite Q.
- The minimal solution satisfies the forward equation P_t′(∅,ζ) = Σ_ξ P_t(∅,ξ)Q(ξ,ζ), and every column of Q is finite.
- Iterating, P_t(∅,∅) is C^∞ with p^{(n)}(t) = Σ_ξ P_t(∅,ξ)Qⁿ(ξ,∅). The sum is finite: Qⁿ(·,∅) is supported at
  graph distance ≤ n from ∅. Let t → 0+. ∎

So the Taylor coefficients in (H) are p^{(n)}(0+), and:

## Theorem 1
For all n ≥ 0, AZ(n) = (Lⁿ)_{∅∅} = ⟨δ_∅, Lⁿ δ_∅⟩.

There is a positive Borel measure μ on [0, ∞) with μ([0, ∞)) = 1, infinite support and all moments finite, such that

    AZ(n) = ∫ λⁿ dμ(λ),     s(n) = Σ_k C(n,k)(−1)^{n−k} AZ(k) = ∫ (λ − 1)ⁿ dμ(λ).

Here s(n) is the critical-point count of Theorem E: AZ(n) = Σ C(n,k)s(k). Its mean is ∫λ dμ = AZ(1) = deg ∅ = 1,
so s(n) are the central moments of μ.

*Proof.*
1. (H) and Proposition 0 give AZ(n) = (−1)ⁿ p^{(n)}(0+) = (Lⁿ)_{∅∅}.
2. L is symmetric on c_c(𝒢), and ⟨v, Lv⟩ = Σ_{edges ab}(v(a) − v(b))² ≥ 0. Let L_F be its Friedrichs extension,
   which is self-adjoint and ≥ 0.
3. L maps c_c into c_c, so δ_∅ ∈ dom L_Fⁿ and L_Fⁿ δ_∅ = Lⁿ δ_∅.
4. Take μ the spectral measure of δ_∅ for L_F: ∫λⁿ dμ = ⟨δ_∅, L_Fⁿ δ_∅⟩ = AZ(n), and supp μ ⊂ [0, ∞).
5. The support is infinite because the Hankel forms below are strictly positive definite. ∎

## Corollary 2 (Stieltjes positivity, strict)
For every k ≥ 1:

    det[AZ(i+j)]_{i,j<k} > 0,     det[AZ(i+j+1)]_{i,j<k} > 0.

This needs no spectral theory. Put v_i = L^i δ_∅ ∈ c_c.
- The Hankel matrix is the Gram matrix ⟨v_i, v_j⟩, and the shifted one is ⟨v_i, L v_j⟩.
- The v_i are linearly independent. v_i is supported at distance ≤ i from ∅ and is nonzero at the single-particle
  configuration {i}, which is at distance exactly i (by induction, its value there is (−1)^i).
- ⟨v, Lv⟩ = 0 with v finitely supported forces v to be constant on the infinite connected graph 𝒢, hence v = 0.
- So both forms are positive definite on span{v_i}.

## Corollary 3 (log-convexity)
AZ(n)² < AZ(n−1)AZ(n+1) for all n ≥ 1.

For odd n = 2i+1 this is the principal 2×2 minor on rows {i, i+1} of the Hankel matrix; for even n = 2i+2, the same
minor of the shifted Hankel matrix. Hence AZ(n+1)/AZ(n) is strictly increasing. For example
AZ(13) > 772724²/163972 = 3641489.89…

## Corollary 4 (Hamburger for s)
det[s(i+j)]_{i,j<k} = det[AZ(i+j)]_{i,j<k} > 0, since s(n) = ⟨δ_∅, (L − 1)ⁿ δ_∅⟩ is the Gram matrix of (L − 1)^i δ_∅.
The determinants are equal because the binomial transform preserves Hankel determinants.

## General α, γ
The process is reversible for π(η) = (α/γ)^{|η|}:
- bulk hops preserve |η| and have rate 1 both ways;
- injection and extraction: π(η)α = π(η + δ_1)γ.

So S = Π^{1/2}(−Q)Π^{−1/2} is a symmetric, non-negative weighted Laplacian, and π(∅) = 1. The proof above therefore
gives, for every α, γ > 0, that m_n(α, γ) := (−1)ⁿ n![tⁿ] P_∅(N_t = 0) = (Sⁿ)_{∅∅} is a Stieltjes moment sequence,
strictly. Only α = γ = 1 gives AZ.
χ_y/ASEP version: not attempted.

## Exact data (stieltjes_check.py)
**The algorithm.** AZ(n) = ⟨v_{⌊n/2⌋}, v_{⌈n/2⌉}⟩, with v_i obtained by i applications of L to δ_∅ on at most 2^{n/2}
configurations. It is an exact integer computation, much faster than localisation or monodromy.

**AZ(0..18).** The values AZ(0..12) reproduce the published and previously computed table exactly; AZ(13..18) are new:
1, 1, 2, 5, 14, 43, 144, 522, 2028, 8357, 36212, 163972, 772724, **3779666, 19151530, 100349894, 542778368,
3024902557, 17336609292**.

**s(0..18).** The values s(0..12) agree with Theorem E's table; s(13..18) are new:
1, 0, 1, 1, 3, 7, 21, 66, 225, 811, 3087, 12358, 51899, **227922, 1043069, 4956651, 24377217, 123734559, 646767279**.

**Hankel determinants** (k = 1..9):
- det[AZ(i+j)]: 1, 1, 1, 2, 11, 157, 8535, 2342412, 2705355465 (identical for s);
- det[AZ(i+j+1)]: 1, 1, 2, 6, 67, 2249, 286578, 167458266, 536804886259.

All are positive, and log-convexity holds for n ≤ 17. This matches the coordinator's independent numbers (7 + 6
determinants).

**Predictions.** AZ(13) = 3779666 and s(13) = 227922 (consistent with the bound 3.64·10⁶). They are conditional on
Theorem H for n ≥ 13. A Gröbner/monodromy count of AZ(13), or of s(13), would test H independently.

## Remarks
- Theorem 1 is a new formula for the dual ML degree: AZ(n) is a signed closed-walk count (Lⁿ)_{∅∅} on the graph of
  half-line exclusion configurations. Equivalently, AZ is the moment sequence of the spectral measure at ∅ of the
  reservoir-coupled exclusion graph.
- The same argument, with Theorem A at τ = 1, shows that (−1)ⁿ χ(T_n), the ML-degree sequence of Theorem C (OEIS
  A264601), is the moment sequence of μ for step SSEP. That is not a single-vertex quantity on a locally finite graph,
  however (the step state has infinitely many neighbours in the two-sided picture), so it needs a separate argument.
  Not claimed.
