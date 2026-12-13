# Colour–position symmetry for ASEP: a short self-contained proof for our layouts (plan + core argument)

Session «Общая теорема», 2026-12-12. Written while UNIFIED_THEOREM.md is frozen for review; nothing there is changed.
Status (after REVIEW_U_AC.md: steps 1–4 confirmed, no error; step 1 conventions checked by the referee): core lemma PROVED below (finite segment, the Hecke-algebra argument); inversion symmetry VERIFIED symbolically
(cp_hecke_check.py: rainbow ASEP n ≤ 5, all t-coefficients ≤ 5, symbolic τ); the layout corollary PROVED; the
infinite-volume limit is the standard finite-propagation step (same as in A1). The layout statement itself was
already VERIFIED by the flags session (cp_asep.py). A referee should check the length conventions in step 1.

## Statement needed
Layout (FLAGS §5b/§9/§10): class 1 on x ≤ 0, class 2 on 1..L (class 3 on L+1..L+L′), holes beyond; ASEP(1, τ), a
stronger (lower) class swaps rightward at rate 1 with a weaker neighbour on its right, at rate τ otherwise.
Q₁ = #class 1 at x ≥ 1, Q₂ = −#class 2 at x ≤ 0 (Q₃ likewise). Claim: jointly
(Q₁, −Q₂) =_d (N₀, N₀ − N_L) (and (Q₁, −Q₂, −Q₃) =_d (N₀, N₀ − N_L, N_L − N_{L+L′})), N_a for one-species step ASEP.

## Proof
1. **Rainbow process = Hecke walk.** On a closed segment of n sites give every site its own colour (site x has
   colour x initially; smaller colour = stronger). Let π_t(x) be the colour at site x. In the Hecke algebra H_n(τ) with
   T_i² = (1 − τ)T_i + τ, right multiplication by T_i − 1 sends T_w to T_{ws_i} − T_w if ℓ(ws_i) > ℓ(w), and to
   τ(T_{ws_i} − T_w) otherwise. This is exactly the generator of the rainbow ASEP (ascent at bond i: rate 1; descent:
   rate τ). Hence Σ_w P(π_t = w) T_w = exp(t Σ_i (T_i − 1)) (coefficients in the T_w basis).
2. **Inversion symmetry.** The anti-involution ι(T_w) = T_{w^{−1}} of H_n(τ) fixes every T_i, hence fixes
   exp(tΣ(T_i − 1)). So P(π_t = w) = P(π_t = w^{−1}) for all w and t. (VERIFIED: cp_hecke_check.py.)
3. **Projection.** Merging consecutive colours into classes commutes with the dynamics, because rates depend only
   on the relative order of the two colours on a bond. So every multi-species ASEP with block initial data is a
   function of π_t.
4. **The layout.** With particles = colours ≤ 0 and class 2 = colours 1..L:
   Q₁ = #{x ≥ 1 : π(x) ≤ 0},  −Q₂ = #{x ≤ 0 : 1 ≤ π(x) ≤ L}.
   Replace π by π^{−1} (step 2): these become #{c ≤ 0 : π(c) ≥ 1} = #holes at sites ≤ 0 = N₀ (conservation) and
   #{c ∈ [1, L] : π(c) ≤ 0} = #particles of the one-species step process in [1, L] = N₀ − N_L. The three-species case
   is the same, with [L+1, L+L′]. No spatial reflection is used, consistent with the flags session's observation.
5. **ℤ.** Let the segment grow; the law of the bounded window converges (clock chains from distance M reach it with
   probability ≤ (Ct)^M/M!), as in A1.

## How to cite correctly
- The inversion symmetry π_t =_d π_t^{−1} for multi-species ASEP on ℤ: Borodin–Bufetov, "Color-position symmetry in
  interacting particle systems" (Ann. Probab., 2021). The Hecke-algebra proof of step 1–2 is due to Bufetov,
  "Interacting particle systems and random walks on Hecke algebras" (2020); the TASEP case is Amir–Angel–Valkó [AAV11].
  Galashin, "Symmetries of stochastic colored vertex models" (2021) gives the general vertex-model version
  (flip/inversion symmetries) from which the ASEP case follows by degeneration.
- Bibliographic details are from memory: Литература should confirm the titles, years and theorem numbers before
  they enter the preprint. Our proof above does not depend on them.
- Wording for the preprint: "Lemma CP holds for ASEP (inversion symmetry of the coloured ASEP; we include the short
  Hecke-algebra proof [Buf20]; see also [BB21], [Gal21])." Then the multi-species reading of Theorem U(A) is PROVED.

## Remaining
- A referee check of step 1 (the normalisation T_i² = (1−τ)T_i + τ, and the ascent/descent convention matching the rates 1/τ).
- After the review of Parts A/C: move this lemma into UNIFIED_THEOREM.md §1 (the multi-species row becomes PROVED).
