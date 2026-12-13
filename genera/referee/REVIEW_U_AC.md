# Referee report on UNIFIED_THEOREM.md, Parts A and C (+ CP_ASEP_PLAN.md)

Independent referee, 2026-12-12. Read: UNIFIED_THEOREM.md §0, §1, §2 Parts A and C; FLAGS.md §8 (P1–P6, used
verbatim by A8); RANK_PROOF_RESEARCH.md Sym-D and H6 (H6 treated as given); CP_ASEP_PLAN.md (coordinator's
addition). No existing file was edited. My own code is in `paper_dgz/unified/review_u/`.

## Verdict

**No mathematical error found in Part A, Part C or CP_ASEP_PLAN steps 1–4.** There are gaps that can be fixed (all
in presentation or completeness, none affecting a formula), and one cited check script does not run as shipped.

- Part A (ASEP side, any τ, N thresholds; τ = 0): correct. My checks confirm every identity it uses: A1, A6, A7, A9,
  A4_N, and the composite (U_A') against an exact ASEP generator at τ = 1/3 up to t^6, for five observables, two of
  them genuinely joint. The written proofs of A4_N, A6 and the infinite-volume step of A1 are sketches.
  `dual_check2.py`, the file cited for A1, crashes with a TypeError.
- Part C: C1 is a correct two-line identity. C2 is correct modulo H6, but it uses two things H6 does not state:
  (i) Sym-D *with a tautological insertion*, which extends Sym-D, not H6;
  (ii) the x-variable form of Theorem F's integrand with the boundary weight c(1+2x)/(1+cx).
  There is also a harmless inconsistency about which equivariant lift of the insertion is used. The d ≥ 1 version is
  argued but not checked. The c = 2 strata sentence in (U_C) is missing the hypothesis α = γ = 1.
- CP_ASEP_PLAN step 1 is right: the normalisation T_i² = (1−τ)T_i + τ, right multiplication, ascent at rate 1 and
  descent at rate τ, with π = site → colour. Steps 2–4 give π_t =_d π_t^{−1} and the colour merge for the layout.
  All of this is confirmed exactly on segments with n ≤ 5 sites.

## Step-by-step findings

### Part A

**A1 (hole duality).**
- *Correct.* I checked L_{ASEP(1,τ)} D(·,x) = L^{(k)}_{ASEP(τ,1)} D(η,·) exactly, with symbolic τ, on closed segments
  (L, k) = (4,1), (5,1), (5,2), (5,3), (6,2): 0 mismatches. With the unreversed dual ASEP(1,τ) there are 36–402
  mismatches.
- So the dual really is ASEP with the asymmetry reversed, and the identity holds on a **closed** segment including
  its end bonds. That is what the truncation argument needs.
- The bond-locality paragraph is right, but one sentence is muddled: "not changed by dual moves inside the bond".
  What is meant: for x_i < z the factor τ^{P_{x_i}} sees η(z) + η(z+1), which a swap at (z, z+1) does not change.
  For x_i > z+1 the factor is untouched.
- *Gap (fixable), infinite volume.* D is not a local function: P_x counts all particles to the right of x. The sketch
  should add two things.
  - For step data, D depends on η only through the configuration on [x_1, ∞), which carries finitely many particles.
  - In the graphical coupling of the segment [−L, L] with ℤ, a discrepancy reaches [x_1, ∞) or the right end only
    through a clock chain of length ≈ L. That gives the (Ct)^L/L! bound on both sides of the duality.
  This is standard. Also state the (Ct)^L/L! bound for the dual: the dual particles are finitely many and start at
  fixed x.
- *File issue.* `dual_check2.py` fails as shipped: `run()` is called without its 5th argument `sg`, which raises a
  TypeError. Calling `run(5,2,side,hole,sg)` by hand reproduces the claim for sg = +1: the only solution is
  (p, q) = (τ, 1), for the hole/right-count variant.
  - For sg = −1, the hole/left-count variant also has the dual (τ, 1). This is harmless: the left count is the
    conserved total minus the right count.
  - So "left-count variants admit no ASEP dual" is true only for the sg = +1 family tested. Reword it, and fix the
    call.

**A2 (counting).**
- Correct. M = N_b + b follows from the conserved quantity (#holes ≤ b) − (#particles > b) = b. I re-derived
  P_{h_j} = j − h_j:
  - there are (b − h_j) − (M − j) particles in (h_j, b];
  - there are N_b = M − b particles in (b, ∞).
- The subset sum is Σ_J τ^{ΣJ} = τ^{k(k+1)/2}[M k]_τ. The band version is immediate.
- The interchange E Σ_x = Σ_x E is fine: all terms are ≥ 0 for τ > 0.
- The later interchange with the contour needs Σ_x τ^{Σx} F(x;t) < ∞. It holds because F decays like t^{|x|}/|x|!,
  which beats τ^{−|x|}. Say so in one line.

**A3 (particle–hole reflection).**
- Correct: rates, step data, #holes of η′ in (−∞, −a] = N_a(η), joint in a.
- A2's conservation law is valid for every b, not only b ≤ 0. Here it is used with b = −a ≤ 0.

**A4_N (band identity).**
- *Correct* (checked; see below).
- The proof has the right idea: q-Newton expansion at the nodes γ_2τ^i, then merging the tail of band 1 into band 2.
  Two steps are only asserted:
  - (ii) is stated without proof;
  - the τ-bookkeeping ("collecting z^k and powers of τ gives the stated form") is skipped.
- I checked the bookkeeping. After merging, the band-2 product is ∏_{i<M_2−l}(1 + zγ_2τ^l τ^i), so z′ = zτ^l. The
  exponents add up: l(l−1)/2 + l(k−l) + (k−l)(k−l−1)/2 = k(k−1)/2. This cancels the prefactor τ^{−k(k−1)/2} and
  turns ∏(γ/γ_2 − τ^i)γ_2^l into φ_{1,l}.
- *Gap (fixable):* write these two lines out, and give (ii) its one-line proof: the q-binomial theorem applied to (i).

**A5 (contour formula for the dual).** Correct. I re-derived all five checks.
- The free equation matches the backward generator τu(x+1) + u(x−1) − (1+τ)u(x).
- The exclusion combination τu(x+1,x+1) + u(x,x) − (1+τ)u(x,x+1) gives (τ + ξ_iξ_{i+1} − (1+τ)ξ_i)/(ξ_iξ_{i+1}).
  This cancels the (i, i+1) denominator and leaves an antisymmetric integrand.
- Initial condition, residue at ξ_k = 1: it equals τ^{−(k−1)} times the (k−1)-integrand, which explains the
  τ^{k(k−1)/2} normalisation.
- Initial condition, residue at ξ_k = 1 + τ − τ/ξ_i: the power of ξ_i is x_k − x_i − 1 ≥ 0. This comes from:
  - ξ_k^{−x_k} ξ_i^{−x_i} gives ξ_i^{x_k−x_i};
  - the residue of the pair denominator gives ξ_i^{−1};
  - the numerator ξ_k − ξ_i gives ξ_i^{−1};
  - 1/(1 − ξ_k) gives ξ_i^{+1}.
- One point is not mentioned. After this residue, each other pair (j,k) acquires a pole at ξ_i = ξ_j, which lies on
  the equal contours. It is cancelled by the zero of the numerator of the (i, j) pair factor. The proof should say
  so.
- Uniqueness holds in the weighted norm, because the generator is bounded there.
- The authors' `dual_contour_check.py` passes (ALL OK).

**A6 (τ-symmetrisation).** Identity correct: verified symbolically by me for k = 2, 3. The proof is a terse sketch
of the Tracy–Widom argument (the residue computation is right: f(η,η) = (1−η)(p−qη), f(p/q, η) = p(η − p/q)). Fine
as a sketch; the induction step "by the first variable" deserves two more lines.

**A7 (q-Macdonald).**
- *Correct.* My check: for n ≤ 4 and all r, the sum equals [n r]_τ exactly, with symbolic τ, in the η-variables
  with f(a,b) = 1 + τab − (1+τ)a. I also checked that f(η_d,η_c)/(η_c−η_d) = (X_c − τX_d)/(X_c − X_d).
- Pole cancellation: the wording "the residue there is antisymmetric, so it vanishes" is loose. Cleaner: the sum
  times ∏_{i<j}(X_i − X_j) is an antisymmetric polynomial, hence divisible by the Vandermonde.
- The constant: the degree-0 homogeneous polynomial is a constant. The limit X = (1, s, s², …) gives the inversion
  generating function Σ_C τ^{#{c∈C, d∉C, c<d}} = [n r]_τ. This is correct.
- Observation: the version with the arguments of f swapped also sums to [n r]_τ (checked n ≤ 4). So the swap is not
  a usable corruption. Perturbations of the coefficients of f are rejected (see below).

**A8 (Eulerian convolution).** Correct.
- X^{[u]} ∗ X^{[v]}(B) = X(B) Σ_r u_r v_{n−r} Σ_{|C|=r} ∏ f(η_d,η_c)/(η_c−η_d) = X^{[u⋆v]}(B). This uses P5's
  first formula (independent of f) and A7.
- The identity for ⋆ is δ = (1,0,0,…). The inverse of the all-ones sequence is ι_n = (−1)^n τ^{n(n−1)/2}, because
  Σ_r [n r]_τ (−1)^r τ^{r(r−1)/2} = ∏_{i<n}(1−τ^i) = δ_{n0}.
- I re-did the telescoping for N = 2 and for a middle block. The middle term (χ_{a₂}Y_{a₁−a₂})^{(γ₂)} equals
  (χ_{a₁}X)^{[ιγ₂^n]} ∗ (χ_{a₂}X)^{(γ₂)}. This needs the geometric weight (γ^n) to be multiplicative; it is. The
  [u] weights in general are not multiplicative, but only the geometric ones are pushed through ∗.
- φ_{p,n} = ∏_{i<n}(γ_p − τ^iγ_{p+1}) by the q-binomial theorem.
- Notation: "1 = (1,1,…)" denotes the weight of X itself, not the unit of ⋆. Rename it to avoid confusion.

**A9 (change of variables).** Correct: pair factor, energy and measure, checked symbolically by me. The pair factor
is (X_a − X_b)/(τX_a − X_b); only the product over a ≠ b equals the D2 kernel. That is what is stated.
`mobius.py` prints this.

**Proof of (U_A').** Correct.
- The τ powers cancel: τ^{k(k−1)/2} · τ^k = τ^{k(k+1)/2}, and τ^{x}ξ^{−x} = η^{−x}.
- The measure dμ is completed by the 1/∏(1−η) that comes from X (A6).
- The cross factor G_τ(η_i, η_j) for i in the earlier block is what is left of ∏_{a≠b}G after dividing by
  1/G(η_d, η_c) for d later and c earlier. My generator check confirms this orientation, and the reversed
  orientation is rejected.
- Contours: one needs r < τ (so that |η| = r/τ < 1) and r below the pair-pole distance ≈ τ/(1+τ). Both hold for r
  small. State "r < τ/(1+τ)" explicitly in ξ, i.e. |η| < 1/(1+τ).
- The linear-independence step (triangular in the monomials ∏γ_p^{d_p}) is fine.

**Proof of (U_A) (geometric side).**
- Not in my brief in detail, but I note one *gap (exposition)*. The χ_y-version of FLAGS F1–F4 for N ≥ 2 is asserted
  by reference ("valid for every genus"), not written.
- The ingredients are right: E-polynomial additivity and multiplicativity on Zariski-locally trivial towers, and
  χ_{−τ}(Gr(d, n)) = [n d]_τ.
- What should be said explicitly: for the hyperplanes H_{a_p}, the boundary strata of the flag variety are again of
  the same type, as in the τ = 1 case. This is what produces e^{−(1−τ)t}.
- "k-th moment is O(t^k)": the true order is O(t^{k(k+1)/2}). Harmless.

**A10.** Correct. The t-coefficients of both sides are polynomials in τ:
- generator side: rates and observables are polynomial in τ, and finitely many jump sequences occur at each order;
- contour side: all denominators have constant term 1 in η.
So the τ = 0 and τ < 0 cases follow.

### Part C

**C1.** Correct. It is elementary: 2g(cx)/g(2x) = 2·cx(1+2x)/((1+cx)·2x). The product form follows since
roots(Sym²S^∨) = {x_a+x_b}_{a<b} ∪ {2x_a}. I checked it for k = 3 with symbolic c. ψ² = Sym² − Λ² in K-theory is right.
- The "branched cover" reading is correct as a formula. For a c′-fold cyclic cover branched along D ∈ |c′L|, with
  λ = c₁(L), one has c′∫c(TZ)(1+λ)/(1+c′λ) = c′χ(Z) − (c′−1)χ(D), and I verified the algebra.
- But here λ = 2x_b is a Chern root, not the class of a line bundle on W. So it is a heuristic, and should be
  labelled as such.

**C2. Correct modulo H6, with the following points.**
1. *Uses more than H6, first point: Sym-D with an insertion.* The first sentence of the proof extends Sym-D (Sym-B
   item 3 plus the residue derivation), not H6. The extension is valid: the insertion is a characteristic class of
   S^∨, the localisation and residue derivation are linear in it, and CT_a still extracts the ordinary integral,
   because the equivariant integral of an equivariant lift is a power series in a with that constant term. But it
   should be stated as a lemma ("Sym-D_F"), with this sentence as its proof.
2. *Which lift.* Sym-D's derivation says that the equivariant roots of S^∨ are x_b − a (= y_b). The natural lift of
   e_g(ψ^cS^∨)/e_g(ψ²S^∨) is therefore ∏Φ_c(y_b), which does not depend on a. With it, steps 1–3 of H6 go through
   trivially.
   - The text, and `boundary_twisted_check.py`, use ∏Φ_c(x_b) = ∏Φ_c(y_b + a). This is the lift for S^∨ ⊗ ℂ_a. It is
     equally legitimate (non-equivariantly the same class, same CT_a), and the analyticity argument given for it is
     correct: the pole is at x = −1/c, and Φ_c(x_j) near x_j = 2a is regular.
   - The text should name the lift and add one sentence on why the choice does not matter.
3. *Radii.* Φ_c has a pole at x = −1/c. H6's "all R_b small" must therefore also satisfy R_1 + |a| < 1/c, which
   depends on c. This is harmless for fixed c.
4. *Uses more than H6, second point: Theorem F's integrand in x-variables.* The identification "(2^{−k}×) Theorem F's
   integrand" uses this. Theorem F(iii) is stated in ξ with w_c(ξ); the x-form with boundary weight c(1+2x)/(1+cx)
   is D7's form, not H6's. Cite D7 for it. The numeric check covers it for k ≤ 2.
5. *d ≥ 1.* The same argument with g(x_b)^d is right (ξ^d = g(x)^d, analytic at x = 2a). But it is unchecked, and the
   §1 table lists it as "same as above". Label it "argument as for d = 0, not checked".
6. *(U_C), c = 2 strata sentence.* "n![tⁿ]P(N_t = c′) = χ{corank = c′}" holds only for α = γ = 1 (ρ_a = 1/2). For
   other α with α + γ = 2 there is a factor (2ρ_a)^k in the moments (H6, Consequences). Add the hypothesis.
7. The factor e^{2t} and the 2^{−k} are consistent with H6's c = 2 case: Φ_2 = 1, and boundary weight 2 gives 2^k.

### CP_ASEP_PLAN.md (coordinator's addition)

1. **Step 1: correct.** In H_n(τ) with T_i² = (1−τ)T_i + τ:
   - for an ascent (ℓ(ws_i) > ℓ(w)), T_wT_i = T_{ws_i};
   - for a descent, writing w = w′s_i, T_wT_i = T_{w′}T_i² = (1−τ)T_w + τT_{ws_i}.
   Hence T_w(T_i − 1) = T_{ws_i} − T_w at an ascent and τ(T_{ws_i} − T_w) at a descent.
   - With π = w as the map site → colour, ws_i swaps the colours at sites i, i+1. An ascent means w(i) < w(i+1):
     the stronger colour is on the left and moves right at rate 1. A descent moves the stronger colour left at rate τ.
     This is the rule stated.
   - Σ_w p_w T_w · Σ(T_i − 1) is the forward equation, and T_e = 1 is the identity start. So Σ_w P(π_t = w)T_w =
     exp(tΣ(T_i−1)). The length conventions are right.
2. **Step 2: correct.** T_w ↦ T_{w^{−1}} is an algebra anti-involution fixing each T_i, so it fixes every polynomial
   in Σ T_i.
3. **Step 3: correct.** It is lumpability. The colours merged into a class must be consecutive, the class order must
   agree with the colour order, and swaps inside a class must be invisible. All three hold for block data.
4. **Step 4: correct.** I re-derived it: Q₁(π) = #{x ≥ 1 : π(x) ≤ 0} ↦ #{c ≤ 0 : π(c) ≥ 1}, which is the number of
   holes at sites ≤ 0, i.e. N₀. The pair (Q₁, −Q₂) is transformed by the same π ↦ π^{−1}, so the identity is joint.
   No spatial reflection is needed. The identity is exact on every closed segment, so the ℤ limit is the same
   finite-propagation step as in A1.
5. The citations (Bufetov 2020, Borodin–Bufetov 2021, Galashin 2021, AAV11) were not checked by me. The authors
   already flag them as "from memory". The proof does not depend on them.

## Independent checks

All files are in `paper_dgz/unified/review_u/`. They were written from the statements, before I ran the authors'
scripts.

| file | what | result |
|---|---|---|
| rv_identities.py | A7 (n ≤ 4, all r, symbolic τ); A6 (k = 2, 3); A9 (pair, energy, measure, A7 factor in X); A4_N (layouts (1,3), (2,4), (3,3), (0,4), (2,5), (1,2,4), (2,3,5), (1,1,3), all k: 39 cases); C1 (single and k = 3 product, symbolic c) | all True |
| rv_duality.py | A1 on closed segments, symbolic τ, L ≤ 6, k ≤ 3 | 0 mismatches |
| rv_asep.py (+ rv_asep.log) | (U_A') vs the exact ASEP(1, 1/3) generator, step data on [−6, 7] (exact to t^6), coefficients t^0..t^6; cases below | all 5 match |
| rv_hecke_cp.py (+ .log) | CP plan: Hecke relations of the right-regular representation, Σ(R_i − 1) = rainbow generator (n = 3, 4); P(π_t = w) = P(π_t = w^{−1}) to t^5 (n = 3, 4); layout (Q₁, −Q₂) =_d (N₀, N₀ − N_L) on segments −1..2 (L = 1, 2) and −2..3 (L = 1), to t^5, symbolic τ | all True |

Logs: rv_identities.log, rv_a7_corrupt.log, rv_duality.log, rv_asep.log, rv_asep_corrupt_obs.log, rv_hecke_cp.log.

The five cases of rv_asep.py, as E[...] → coefficients of t^0..t^6:

- E[[N₀ 1]_τ] → 0, 1, −2/3, 11/27, −17/81, 443/4860, −743/21870;
- E[[N₀ 2]_τ] → 0, 0, 0, 0, 1/12, −1/9, 7/81;
- E[[N₁ 1]_τ] → 0, 0, 1/2, −4/9, 19/72, −10/81, 281/5832;
- E[[N₁ 1]_τ [N₀−1 1]_τ] (joint, a = (1, 0), d = (1, 1)) → 0, 0, 0, 0, 1/12, −1/9, 115/1296;
- E[[N₂ 1]_τ [N₀−1 1]_τ] (joint, a = (2, 0)) → 0, 0, 0, 0, 0, 1/24, −37/540.

On the contour side I computed iterated residues at η = 0 with equal small circles (no nesting).

**Authors' scripts.**

| script | result |
|---|---|
| mobius.py | runs; correct output |
| boundary_adams.py | True / True |
| qband_identity.py | True |
| qband3_identity.py | True |
| dual_contour_check.py | ALL OK |
| cp_hecke_check.py | n ≤ 5: True |
| dual_check2.py | **crashes (TypeError: `sg` missing)**; with the argument supplied by hand it gives (p, q) = (τ, 1) as claimed |
| asep_chain_check.py | τ = 1/3, 3, −2; k = 1, 2; n ≤ 5: all match |
| asep_flags_check.py | (A) and (B) True; (C) all 12 cases match, n ≤ 5 by default; the saved .log has n ≤ 6 |
| boundary_twisted_check.py | ALL OK: k = 1, m ≤ 7 and k = 2, m ≤ 6; c = 1, 3, 1/2, 2 |

**Cross-agreement with my code.**
- The authors' n![t^n] values for (a, k₁, k₂) = (1, 1, 2) at τ = 1/3 are 2, −40/3, 575/9. Divided by n! these are
  exactly my independent values 1/12, −1/9, 115/1296 for a = (1, 0), d = (1, 1).
- Their (2, 1, 2) values 5 and −148/3 give my 1/24 and −37/540.
- Their (1, 1, 1) values give my 1/2, −4/9, 19/72.

## Corruption tests (the checks are sensitive)

| corruption | where | result |
|---|---|---|
| dual rates not reversed: ASEP(1, τ) | rv_duality.py | 36–402 mismatches per (L, k) (rejected) |
| pair factor f(a,b) = 1 + τ²ab − (1+τ)a (wrong power of τ) | rv_a7_corrupt.py | sums 2τ+1 (n=3, r=1) ≠ [3 1]_τ (rejected) |
| pair factor f = 1 + τab − (1+τ²)a; f = 1 + τab − 2a | rv_a7_corrupt.py | rejected |
| band weight φ_{p,n} = ∏(γ_p − τ^{i+1}γ_{p+1}) (shifted power) | rv_identities.py | A4 False (rejected) |
| boundary identity without the factor 2 | rv_identities.py | False (rejected) |
| cross-block factor reversed, G(η_j, η_i) | rv_asep.py | t^4: −1/12 vs 1/12 (rejected) |
| τ = 1 measure dη/(1−η)² instead of dη/((1−η)(1−τη)) | rv_asep.py | t^5: −1/12 vs −1/9 (rejected) |
| energy 1/η + η − 1 − τ (τ dropped from the η term) | rv_asep.py | t^3: 20/27 vs 11/27 (rejected) |
| observable N₀ instead of [N₀ 1]_τ | rv_asep_corrupt_obs.py | t^4: −25/162 vs −17/81 (rejected) |
| colour 0 swaps at double rate (non-Hecke rates) | rv_hecke_cp.py | inversion symmetry fails (rejected) |
| wrong layout target | rv_hecke_cp.py | rejected |

Two corruptions were *not* rejected, and both are explained:

- f with its arguments swapped in A7 gives another true identity.
- C(N₀, 2) in place of [N₀ 2]_τ cannot be told apart before t^9, because N₀ = 3 needs 9 jumps. This line of
  rv_asep.log is therefore uninformative, which is why rv_asep_corrupt_obs.py replaces it with the k = 1 corruption.

## Required fixes

1. `dual_check2.py`: pass `sg` (or default `sg=1`). Reword "left-count variants admit no ASEP dual": with sg = −1 the
   hole/left-count variant has the same dual, being equivalent through the conserved total.
2. A1: add the infinite-volume sentence. D depends on [x_1, ∞) only through finitely many particles. Give the
   graphical-coupling bound for both sides of the duality, and note that the duality holds on the closed segment
   including its end bonds.
3. A2 / proof of (U_A'): one line on why Σ_x τ^{Σx}F(x;t) and the η-sum converge. Give the contour constraint
   r < τ/(1+τ) in ξ.
4. A4_N: write (ii)'s proof and the τ-exponent bookkeeping, as above.
5. A5 step 4: mention that the pole at ξ_i = ξ_j created by the ξ_k-residue is cancelled by the zero of the (i, j)
   numerator.
6. A7: replace the residue sentence by the Vandermonde-divisibility argument.
7. A8: rename "1 = (1,1,…)", which is not the unit of ⋆.
8. Proof of (U_A): either write the χ_y flag localisation (F1–F4 with χ_y) or mark that sentence as "by the same
   argument as FLAGS F1–F4, not rewritten". Correct "O(t^k)" to O(t^{k(k+1)/2}).
9. C2:
   - state Sym-D with an insertion as a lemma (this goes beyond H6);
   - name the equivariant lift (∏Φ_c(x_b − a) is Sym-D's own and a-free; ∏Φ_c(x_b) is also valid) and say why
     CT_a is unaffected;
   - cite D7 for the x-form of Theorem F;
   - make the radii c-dependent.
10. (U_C) and §1: add "α = γ = 1" to the c = 2 strata statement. Label the d ≥ 1 case as unchecked. Label the
    branched-cover reading as heuristic.
11. CP_ASEP_PLAN: nothing to fix in steps 1–4. Before the citations go in, Литература should verify them.
