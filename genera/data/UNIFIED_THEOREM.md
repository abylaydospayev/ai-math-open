# One theorem: current statistics of exclusion processes = Hirzebruch genera of kernel strata

Session «Общая теорема», 2026-12-12. Folder paper_dgz/unified/ (nothing outside it was edited).
Labels: **PROVED** (proof written here or in a refereed file), **PROVED\*** (proof written, referee pending),
**VERIFIED** (exact rational/symbolic checks, finitely many cases), **QUOTED**, **HYPOTHESIS**, **OPEN**.
New in this note: Part A (our own proof of the ASEP/χ_y side, one-point law at any bond and flags at τ ≠ 1, for any
number of species, modulo one q-identity that is proved) and Part C (gap (d): the boundary weight is an Adams
operation; the half-line kernel for every rate c is a twisted Euler characteristic of the Lagrangian incidence).
Gap (a) was closed by Ресерч (H6, RANK_PROOF_RESEARCH.md). Gap (c) (segment) is another session's, not touched.

---------------------------------------------------------------------------------------------------------------------

## 0. The statement

**Genus data.** τ ∈ ℂ, y = −τ. χ_{−τ} is the Hodge–Deligne χ_y-genus with compact supports (additive on strata);
χ_{−1} = χ (τ = 1), χ_0 = Todd/arithmetic genus with compact supports (τ = 0). Its normalised characteristic series
Q_y gives g = z/Q_y(z). Put X = e^{(1−τ)x} and

    η = g(x) = (X − 1)/(X − τ)          (τ = 1: η = x/(1 + x)).

In the variable η every factor of every case is rational with coefficients in ℤ[τ]:

    pair factor     G_τ(η_a, η_b) = (η_b − η_a)/(1 + τη_aη_b − (1+τ)η_a)        ( = g(x_a − x_b) )
    energy          ε_τ(η) = 1/η + τη − 1 − τ                                    ( = (log g)'(x) )
    measure         dμ(η) = dη / (2πi (1 − η)(1 − τη))                           ( = dx )
    bond shift      η^a                                                         ( = g(x)^a = e_g((S^∨)^{⊕a}) )

(Lemma A9 below; τ = 1 gives the S3 integrand (ξ_b − ξ_a)/(1 + ξ_aξ_b − 2ξ_a), ε = ξ + 1/ξ − 2, dξ/(1 − ξ)².)

**Geometric side (type A).** C generic m×m, generic flag H_{a_1} ⊂ H_{a_2} ⊂ … ⊂ H_{a_N} = ℂ^m of codimensions
a_1 ≥ a_2 ≥ … ≥ a_N = 0. For c = (c_1 ≤ … ≤ c_N) let

    T_m^{(c)} = { y ∈ (ℂ*)^m : dim( ker(C + diag y) ∩ H_{a_p} ) = c_p for p = 1..N }.

**Geometric side (type C).** C generic symmetric; W^sym_k(m) ⊂ (ℙ¹)^m × Gr(k, m) the Lagrangian kernel incidence
(Theorem E, Sym-B), S its tautological bundle with Chern roots x_b.

**The class 𝔓 of processes.** Nearest-neighbour exclusion with Poisson clocks on
- (A) Γ = ℤ, jumps right at rate 1, left at rate τ (ASEP; τ = 1 SSEP, τ = 0 TASEP), step initial data
  (ℤ_{≤0} full), observable the height vector (N_{a_1}(t), …, N_{a_N}(t)), N_a = #particles in ℤ_{>a};
  for τ = 1 also two-sided Bernoulli(ρ_a | ρ_b) data with the current Q_t (one counting variable ω);
- (C) Γ = ℤ_{≥1}, τ = 1, a reservoir at site 1 with injection α / extraction γ, c = α + γ; empty start (any bond d)
  or Bernoulli(ρ_b) start (bond d = 0 only).

**Theorem U.** Let a process of 𝔓 and its observable be given. Then the exponential generating function in t of the
genus of the corresponding kernel strata is the law of the observable:

(A) for every τ, every N ≥ 1 and every c,

    Σ_m (t^m/m!) χ_{−τ}(T_m^{(c)}) = e^{−(1−τ)t} · P_step( N_{a_p}(t) = c_p, p = 1..N ).              (U_A)

Equivalently, in moment form, for d = (d_1..d_N), K_p = d_1 + … + d_p, k = K_N:

    E_step[ ∏_p [ N_{a_p} − K_{p−1} choose d_p ]_τ ]
      = (1/∏ d_p!) ∮ ∏_{i≠j, same block} G_τ(η_i, η_j) ∏_{i ∈ block p < q ∋ j} G_τ(η_i, η_j)
                       ∏_p ∏_{i ∈ block p} η_i^{a_p} ∏_i e^{t ε_τ(η_i)} dμ(η_i),                          (U_A')

all contours |η_i| = r small (the integral is the constant term of a Laurent series; no nesting).

(C) (Euler genus, τ = 1) for every c > 0 and d ≥ 0, with H_k(t; c, d) the nested residue of Theorem F,

    Σ_m (t^m/m!) ∫_{W^sym_k(m)} c(TW) · e_g(ψ^c S^∨) e_g(S^∨)^{d} / e_g(ψ² S^∨) = e^{2t} 2^{−k} H_k(t; c, d),     (U_C)

and H_k(t;c,d) = ρ_a^{−k} E[C(N_t^{(d)}, k)] (empty start), H_k(t;c,0) = coefficient of ω^k in E[e^{λQ_t}] (any ρ_b).
Here e_g(V) = ∏_{roots w of V} g(w), g(z) = z/(1+z), and ψ^c is the Adams operation (Chern roots multiplied by c;
for non-integer c it acts on H^{2i} by c^i). At c = 2 the integrand is c(TW) e_g(S^∨)^d (the Lagrangian Euler
characteristic itself), and for α = γ = 1 (ρ_a = 1/2) and an empty start, with the fibre/stratum sieve, this is:
n![tⁿ] P(N_t = c′) = χ{y ∈ (ℂ*)ⁿ : corank(C + diag y) = c′}, C generic symmetric. (For other α with α + γ = 2 the
k-th moment carries an extra factor (2ρ_a)^k.)

**One-line summary.** In every case the integrand is (Grassmannian or flag localisation integrand of the genus)
× (Euler classes e_g of tautological insertions): (S^∨)^{a} ↔ bond position a, Λ²S^∨ in the denominator ↔ a
reflecting end, ψ^c S^∨/ψ²S^∨ ↔ reservoir rate c, flag cross-roots ↔ several species; Σ over the number m of ℙ¹
factors ↔ time.

---------------------------------------------------------------------------------------------------------------------

## 1. What is covered (status of Theorem U, case by case)

| case | genus | status | where |
|---|---|---|---|
| A, N = 1, a = 0, two-sided Bernoulli, current (one ω) | χ | PROVED (refereed ×3) | S1–S3, Theorem C |
| A, N = 1, any a, step | χ | PROVED | D3 (τ = 1) |
| A, N ≥ 1 (multi-point height law / N species via CP), step | χ | PROVED | FLAGS.md §8 |
| **A, N = 1, any a, step ASEP** (G_q and D3 at τ ≠ 1) | χ_{−τ} | **PROVED** (own proof; refereed once, REVIEW_U_AC.md; replaces the BCS/TW quotation) | Part A |
| **A, N ≥ 2, step ASEP (multi-point height law)** | χ_{−τ} | **PROVED** (refereed once) | Part A (A4_N, A8) |
| A, τ = 0 (TASEP) | Todd | PROVED (specialisation, A10; refereed once) | Part A |
| A, N species of ASEP with block data | χ_{−τ} | **PROVED**: height law (Part A) + colour–position symmetry for ASEP by the Hecke-algebra argument (CP_ASEP_PLAN.md steps 1–5, refereed once; also in Bufetov 2020, Borodin–Bufetov 2021, references to be confirmed by Литература) | CP_ASEP_PLAN.md |
| C, half-line SSEP, bond 0, any α, γ, any ρ_b | χ (twisted for c ≠ 2) | particle side PROVED* (Theorem F, review 4: no error); geometric reading c = 2 PROVED* (H6, review 5 pending); **c ≠ 2: (U_C) PROVED\* modulo H6** (refereed once: no error) + VERIFIED | Part C |
| C, interior bond d, empty start | χ (twisted) | particle side PROVED* (F(ii)); twisted geometric reading: argument as for d = 0, NOT CHECKED for c ≠ 2 | Part C |
| C, interior bond d ≥ 1, Bernoulli(ρ_b > 0) start | – | NOT of this form (blind test D2 FAILED); k = 1 formula PROVED*, k ≥ 2 OPEN | preprint §5.7 |
| A, two-sided Bernoulli ASEP (τ ≠ 1) | – | NOT of this form (no single ω; §5.3) | |
| half-line ASEP, χ_y | χ_y | HYPOTHESIS (mirror 1/g_y(x_a+x_b), boundary e_g(ψ^c)/e_g(ψ²) by analogy); not derived | |
| segment (two reservoirs, affine C) | – | other session | |
| elliptic genus | – | OPEN (no stochastic model) | |

Correction found while writing (not an error in any claimed case): the preprint's remark "the naive k-particle
subset sum does not equal the τ-binomial moment" is right for particle subsets with the particle duality; the
correct statement is Lemma A2: with the **hole** duality and the weight τ^{Σx}, the subset sum over holes IS the
τ-binomial moment. That is what makes the τ ≠ 1 proof a verbatim lift of S1–S3.

---------------------------------------------------------------------------------------------------------------------

## 2. The proof (one argument, four steps)

### Part A: type A, any τ (gap (b))

Notation: ASEP(p, q) = jumps right at rate p, left at rate q. The process is ASEP(1, τ). Proofs are written for
0 < τ ≤ 1 (contours below exist); both sides of (U_A') have t-coefficients in ℤ[τ] (generator rates and τ-binomials
are polynomial; χ_{−τ} is polynomial), so the identity extends to all τ ∈ ℂ, in particular τ = 0 (A10).

**A1. Duality (PROVED; VERIFIED on segments L ≤ 7, k ≤ 3, dual_check2.py).** For x_1 < … < x_k put

    D(η, x) = ∏_i (1 − η(x_i)) τ^{P_{x_i}(η)},     P_x(η) = #{particles of η in (x, ∞)}.

Then L_{ASEP(1,τ)} D(·, x)(η) = L^{(k)}_{ASEP(τ,1)} D(η, ·)(x), the dual being k-particle ASEP with the asymmetry
reversed.
*Proof.* Both generators are sums over bonds (z, z+1). D depends on (η(z), η(z+1)) only through the factors of
x_i ∈ {z, z+1} and through P_{x_i} for x_i = z (which counts η(z+1)); for x_i < z the count contains
η(z) + η(z+1), which a swap at (z, z+1) does not change; for x_i > z+1 the factor is untouched. So the identity is a
bond-local statement on 4 × 4 states (configurations of the bond × positions of x inside it), checked case by case;
dual_check2.py checks all of them on segments, and also shows that the reversed rates (p, q) = (τ, 1) are the
unique dual ASEP rates for the hole/right-count function, and that the particle variants admit no ASEP dual (the
hole/left-count variant with τ^{−P_left} has the same dual: it differs by the conserved total).
*Infinite volume.* The identity holds on every closed segment [−L, L], end bonds included (the end bonds simply have
no outer neighbour on either side). Take step data on [−L, 0]. For step-like η, D(η, x) depends on η only through
[x_1, ∞), which carries finitely many particles. Couple the segment and ℤ by the same clocks: a discrepancy can reach
[x_1 − 1, ∞) only through a chain of rung clocks of length ≥ L − |x_1|, probability ≤ (Ct)^{L−|x_1|}/(L−|x_1|)!; the
same bound holds for the dual side (k particles started at fixed x, which reach an end of the segment only through
such a chain). Since |D| ≤ 1 for 0 < τ ≤ 1, both sides converge as L → ∞. ∎

**A2. Counting (PROVED).** Let η be reachable from step data and b ∈ ℤ_{≤0}. The holes of η in (−∞, b] are
h_1 < … < h_M with M = N_b(η) + b (conservation across the bond (b, b+1)), and P_{h_j}(η) = j − h_j. Hence

    Σ_{x_1<…<x_k ≤ b} τ^{Σ x_i} D(η, x) = Σ_{J ⊂ [M], |J| = k} τ^{Σ J} = τ^{k(k+1)/2} [M choose k]_τ.

With a band weight ω(x) = γ_p for −a_{p−1} < x ≤ −a_p (a_0 = ∞, thresholds a_1 ≥ … ≥ a_N = 0) the left side
becomes Σ_J ∏_p γ_p^{|J ∩ B_p|} τ^{ΣJ}, where B_p are the consecutive rank intervals of the holes in the bands.
(The conservation law (#holes ≤ b) − (#particles > b) = b holds for every b; it is used with b = −a ≤ 0.) ∎
*Convergence.* F^τ_k(x; t) ≤ P(some particle travels ≥ |x_1|) ≤ k(Ct)^{|x_1|}/|x_1|!, which beats τ^{−|x|}; so
Σ_x τ^{Σx}F^τ_k(x; t) < ∞ and all interchanges of Σ_x with E are justified (terms ≥ 0 for τ > 0).

**A3. Particle–hole reflection (PROVED).** η′(x) = 1 − η(1 − x) maps ASEP(1, τ) to itself and step data to step data
(a pair particle–hole at (z, z+1) becomes particle–hole at (−z, 1−z)). Since #holes of η′ ≤ −a equals
N_a(η) and the conservation of A2, jointly in a:
(N_{−a_p}(η_t) − a_p)_p =_d (N_{a_p}(η_t))_p. ∎

**A4_N. Band identity (PROVED; VERIFIED N ≤ 6 for two bands, qband_identity.py; N ≤ 5 for three bands,
qband3_identity.py).** For rank intervals B_1 = [1, M_1], B_2 = (M_1, M_2], …, B_N = (M_{N−1}, M_N],

    Σ_{|J|=k} ∏_p γ_p^{|J∩B_p|} τ^{ΣJ − k(k+1)/2} = Σ_{d_1+…+d_N = k} ∏_p φ_{p,d_p} [M_p − K_{p−1} choose d_p]_τ,
    φ_{p,n} = ∏_{i<n} (γ_p − τ^i γ_{p+1}),  γ_{N+1} := 0.

*Proof.* Since Σ_{J} ∏_{i∈J} w_i = ∏_i(1 + w_i), the left side is [z^k] τ^{−k(k−1)/2} ∏_p ∏_{i∈B_p}(1 + zγ_pτ^{i−1}).
(i) q-Newton: γ^j = Σ_l [j l]_τ ∏_{i<l}(γ − τ^i). Induction on j, using γ∏_{i<l}(γ−τ^i) = ∏_{i<l+1}(γ−τ^i) + τ^l∏_{i<l}(γ−τ^i)
and q-Pascal [j+1 l] = [j l−1] + τ^l[j l].
(ii) For every M:

    ∏_{i<M}(1 + zγτ^i) = Σ_l [M l]_τ z^l τ^{l(l−1)/2} ∏_{i<l}(γ − τ^i) ∏_{i=l}^{M−1}(1 + zτ^i).

Proof: by the q-binomial theorem the left side is Σ_j [M j] τ^{j(j−1)/2} z^j γ^j; insert (i) and use
[M j][j l] = [M l][M−l j−l]; with j = l + n, τ^{j(j−1)/2} = τ^{l(l−1)/2} τ^{n(n−1)/2} τ^{ln}, and the inner sum
Σ_n [M−l n] τ^{n(n−1)/2}(zτ^l)^n = ∏_{i=l}^{M−1}(1 + zτ^i) is the q-binomial theorem again.
(iii) Apply (ii) to band 1 with γ = γ_1/γ_2 and z ↦ zγ_2: the band-1 product becomes
Σ_l [M_1 l] z^l τ^{l(l−1)/2} ∏_{i<l}(γ_1 − τ^iγ_2) · ∏_{i=l}^{M_1−1}(1 + zγ_2τ^i). The last factor joins band 2 into a
single band of weight γ_2 on the ranks l+1..M_2; in the rank variable shifted by l it is ∏_{i<M_2−l}(1 + (zτ^l)γ_2τ^i),
i.e. the same problem with N − 1 bands, M_p − l and z′ = zτ^l.
(iv) Bookkeeping: by induction the (N−1)-band part contributes [z′^{k−l}] = τ^{(k−l)(k−l−1)/2} Σ ∏_{p≥2} φ_{p,d_p}
[·]_τ, and z′^{k−l} = z^{k−l}τ^{l(k−l)}. The exponents add up: l(l−1)/2 + l(k−l) + (k−l)(k−l−1)/2 = k(k−1)/2, which
cancels τ^{−k(k−1)/2}. With l = d_1 this is the stated form. ∎

**A5. Contour formula for the dual (PROVED; VERIFIED k ≤ 3, 16 starting points, τ = 1/3, 3, n ≤ 5:
dual_contour_check.py).** For the k-particle ASEP(τ, 1) and x_1 < … < x_k, 0 < r small,

    F^τ_k(x; t) := P_x(all particles in ℤ_{≥1} at t)
      = τ^{k(k−1)/2} ∮ ∏_{i<j} (ξ_j − ξ_i)/(τ + ξ_iξ_j − (1+τ)ξ_i) ∏_i ξ_i^{−x_i} e^{t(τ/ξ_i + ξ_i − 1 − τ)} dξ_i/(2πi(1 − ξ_i)).

*Proof* (the five checks of S2, verbatim with τ):
1. free equation: ξ^{−x}(τ/ξ + ξ − 1 − τ) = τξ^{−(x+1)} + ξ^{−(x−1)} − (1+τ)ξ^{−x} (backward equation of ASEP(τ,1));
2. exclusion: τu(…, x+1, x+1, …) + u(…, x, x, …) − (1+τ)u(…, x, x+1, …) produces
   (τ + ξ_iξ_{i+1} − (1+τ)ξ_i)/(ξ_iξ_{i+1}), which cancels the (i, i+1) denominator; the rest is antisymmetric in
   (ξ_i, ξ_{i+1}) on equal contours, so the integral vanishes;
3. (no boundary in type A);
4. initial condition: if x_1 ≤ 0 the ξ_1-integrand is analytic in the disc (the pole τ/(1+τ−ξ_j) is outside); if
   x_1 ≥ 1 move the ξ_k-contour to ∞: no residue at ∞ (x_k ≥ k), the residue at ξ_k = 1 is
   ∏_{i<k} (1 − ξ_i)/(τ(1 − ξ_i)) = τ^{−(k−1)} times the (k−1)-integrand (this is why the normalisation is
   τ^{k(k−1)/2}), and the residues at ξ_k = (1+τ) − τ/ξ_i vanish to order ≥ x_k − x_i − 1 ≥ 0 in ξ_i at 0, so their
   ξ_i-integrals are 0 (after this residue each other pair (j, k) has a pole at ξ_i = ξ_j, on the equal contours;
   it is cancelled by the zero of the numerator ξ_j − ξ_i of the (i, j) pair factor); induction gives Φ(x; 0) = 1{x_1 ≥ 1};
5. uniqueness: Gronwall in the weighted norm sup |u(x)| r^{Σ|x_i|}. ∎

**A6. τ-symmetrisation identity (PROVED; VERIFIED k = 2, 3 symbolically, asep_flags_check.py (A)).**
With f(a, b) = 1 + τab − (1+τ)a and G(η) = η_1^{k−1}η_2^{k−2}⋯η_{k−1}/∏_j(1 − η_1⋯η_j),

    Σ_{σ∈S_k} sgn σ ∏_{i<j} f(η_{σj}, η_{σi}) G(σ η) = (−1)^{k(k−1)/2} ∏_{i<j}(η_j − η_i) / ∏_j (1 − η_j).

*Proof.* Induction on k, grouping σ by l = σ(k). Since G(η) = (∏_{i<k}η_i) G_{k−1}(η_1..η_{k−1})/(1 − η_1⋯η_k), the
pairs (i, k) contribute ∏_{j≠l} f(η_l, η_j), and sgn σ = (−1)^{k−l} sgn σ′. With the induction hypothesis and
Δ_{∖l} = (−1)^{l−1}Δ/∏_{j≠l}(η_j − η_l) (Δ = ∏_{i<j}(η_j − η_i)) the left side becomes

    (−1)^{k(k−1)/2} Δ/(∏_j(1 − η_j)(1 − ∏η_j)) · Σ_l (1 − η_l) ∏_{j≠l} f(η_l, η_j) η_j/(η_j − η_l)

(signs: (k−1)(k−2)/2 + (k−1) = k(k−1)/2). So it suffices that Σ_l (1 − η_l)∏_{j≠l} f(η_l, η_j)η_j/(η_j − η_l) = 1 − ∏η_j.
Write f = (1+τ)f̂, f̂(a, b) = p + qab − a, p = 1/(1+τ), q = τ/(1+τ), p + q = 1; then it suffices that the f̂-sum is
p^{k−1}(1 − ∏η_j), since (1+τ)p = 1. This is the residue theorem for F(z) = ∏_j [f(z, η_j) η_j/(η_j − z)] / (z(p − qz)) (with f normalised by p + q = 1):
Res_0 = p^{k−1}, Res_{p/q} = −p^{k−1}∏η_j (since f(p/q, η) = p(η − p/q)), Res_{η_l} = −(1 − η_l)∏_{j≠l}(…) (since
f(η, η) = (1 − η)(p − qη)), no residue at ∞. This is the identity of TW08a (1.6) for general (p, q); at τ = 1 it is
Ресерч's (★). ∎

**A7. q-Macdonald identity (PROVED; VERIFIED n ≤ 4, all r, asep_flags_check.py (B)).**

    Σ_{C ⊂ [n], |C| = r} ∏_{c∈C, d∉C} f(η_d, η_c)/(η_c − η_d) = [n choose r]_τ.

*Proof.* In X (Lemma A9) each factor is (X_c − τX_d)/(X_c − X_d). Let H be the sum and V = ∏_{i<j}(X_i − X_j). Then
H·V is a polynomial (every denominator divides V), and it is antisymmetric because H is symmetric. An antisymmetric
polynomial is divisible by V, so H is a polynomial; it is homogeneous of degree 0, hence constant. Let X = (1, s, s², …), s → ∞: the factor → 1 if c > d and → τ if c < d, so the
constant is Σ_C τ^{#{c∈C, d∉C, c<d}} = [n r]_τ. (τ = 1: the identity (M) of FLAGS §8.) ∎

**A8. Weighted set-function algebra (PROVED).** Use FLAGS §8 P3 verbatim with f as in A6 (P3 uses no property of f).
For a sequence u = (u_0 = 1, u_1, …) put X^{[u]}(B) := u_{|B|} X(B), X := Alt[S_0] = (−1)^{|B|(|B|−1)/2}Δ_B/∏_B(1−η)
(A6). Then, by P5's first formula and A7,

    X^{[u]} ∗ X^{[v]} = X^{[u⋆v]},     (u⋆v)_n = Σ_r [n r]_τ u_r v_{n−r}     (Eulerian / q-exponential convolution),

and the same for χ_b X (χ_b is multiplicative). ⋆ is commutative and associative (it is the product of the Eulerian
generating functions Σ u_n z^n/[n]_τ!), with unit δ = (1, 0, 0, …). The all-ones sequence 𝟙 = (1, 1, …) (the weight of
X itself, not the unit) has inverse ι_n = (−1)^n τ^{n(n−1)/2}, since Σ_r [n r]_τ(−1)^rτ^{r(r−1)/2} = ∏_{i<n}(1−τ^i) = δ_{n0}.
Only the geometric weights (γ^n) are pushed through ∗ (they are multiplicative); general [u] weights are not.
From (R) X = χ_aX ∗ Y_a: Y_a = (χ_aX)^{[ι]} ∗ X. Insert into (B) and telescope as in P6:

    Alt[S_ω] = (χ_{a_1}X)^{[φ_1]} ∗ (χ_{a_2}X)^{[φ_2]} ∗ … ∗ X^{[φ_N]},   φ_{p,n} = Σ_r [n r]_τ γ_p^r ι_{n−r} γ_{p+1}^{n−r} = ∏_{i<n}(γ_p − τ^iγ_{p+1}).   (★N_τ)

**A9. Change of variables (PROVED; VERIFIED symbolically, mobius.py).** With η = (X − 1)/(X − τ):
G_τ(η_a, η_b) = (X_a − X_b)/(τX_a − X_b), ε_τ(η) = h(X) = (1−τ)²X/((X−1)(X−τ)), dη/((1−η)(1−τη)) = dX/((1−τ)X),
and the small circle |η| = r is a small loop around X = 1. Since ∏_{a≠b} is invariant under a ↔ b,
∏_{a≠b} G_τ = ∏_{a≠b}(X_a − X_b)/(X_a − τX_b), the kernel of D2(a). The cross factor of block p < q is
G_τ(η_i, η_j) = g_y(x_j − x_i), the one-directional flag factor; η^a = g_y(x)^a is D3's rectangular factor.

**Proof of (U_A').** By A3 and A2 with b = 0 and band weights, then A1 and D(step, y) = 1{all y_i ≥ 1}:

    τ^{k(k+1)/2} E_step[ Σ_J ∏γ_p^{|J∩B_p|} τ^{ΣJ−k(k+1)/2} ]  =  Σ_{x_1<…<x_k≤0} ∏ω(x_i) τ^{x_i} F^τ_k(x; t),

with the bands taken for (N_{a_p}) (A3). Insert A5, substitute ξ = τη (the pair factor becomes G_τ(η_i, η_j) and
the prefactors τ^{k(k−1)/2}·τ^k cancel τ^{k(k+1)/2}), and sum: Σ ∏ω(x_i)η_i^{−x_i} = S_ω(η) (absolutely convergent for
|η| < 1). Contours: |ξ| = r with r < τ/(1+τ), i.e. |η| < 1/(1+τ): then |η| < 1 and the pair poles stay outside.
Symmetrise as in FLAGS P2 (equal contours) and use (★N_τ); expanding over ordered partitions exactly as in
P6 gives Σ_d ∏_p φ_{p,d_p} × (right side of (U_A')). By A4_N the left side is Σ_d ∏_p φ_{p,d_p} E[∏_p[·]_τ]. The
products ∏_p φ_{p,d_p} are linearly independent polynomials in γ (leading monomial ∏γ_p^{d_p}), so coefficients
agree. ∎

**Proof of (U_A).** The geometric side is the χ_y-version of FLAGS F1–F4, by the same argument, not rewritten here:
- F4's derivation is Theorem D's localisation, valid for every genus;
- boundary strata: for the generic flag of H_{a_p}, the boundary strata of the flag incidence are again flag
  incidences of the same type (Schur complement C′ and H_{a_p} ∩ L, still generic), as for τ = 1; χ_y-additivity as in
  D2(a) then gives the factor e^{−(1−τ)t};
- the fibre over T_m^{(c)} is a Zariski-locally trivial tower of Grassmannian bundles, with
  χ_{−τ} = ∏_p[c_p − K_{p−1} choose d_p]_τ (E-polynomials are multiplicative on such towers).
By A9 its residue equals the right side of (U_A'). The moment sieve inverts the fibre sums; it is finite at each order
t^n, since the k-th moment is O(t^{k(k+1)/2}). ∎

**A10. τ = 0 and τ = 1.** τ = 1 is FLAGS §8 / S1–S3 (all formulas reduce identically). τ = 0: polynomiality in τ of
each t-coefficient, both sides; χ_0 is the compactly supported Todd genus; the dual is then TASEP to the left
(rates (0, 1)) and the limit of the τ^{P} weights is the indicator P = 0 (no particle to the right of the hole).

**Checks of the composite (VERIFIED).**
- asep_chain_check.py: E_step[[N_0 k]_τ] from the exact ASEP generator = (U_A') for k = 1, 2, n ≤ 5,
  τ = 1/3, 3, −2 (all match).
- asep_flags_check.py (C): E_step[[N_a k_1]_τ[N_0 − k_1 choose k_2 − k_1]_τ] from the generator = (U_A') for
  (a, k_1, k_2) ∈ {(1,1,1), (2,1,1), (1,1,2), (1,0,2), (2,1,2), (1,2,2)}, τ = 1/3, −2, n ≤ 6: all 12 match (asep_flags_check.log; e.g. (1,1,2) at τ = 1/3: 2, −40/3, 575/9, the flags
  session's genuinely joint value).
- The geometry ↔ ASEP comparison itself was VERIFIED earlier and independently (D2 k ≤ 3, m ≤ 10; FLAGS §10,
  45 sequences); the blind test F (D1+D3 ↔ χ_y) passed.

### Part B: the one proof, abstractly (what each step uses)

| step | type A (any τ) | type C (τ = 1) |
|---|---|---|
| I. reduction | hole duality A1 + counting A2 + reflection A3 | labels + clocks (H1) |
| II. contour | A5 (five checks; pair factor from the exclusion condition) | H2 (adds mirror factor and boundary residue at ξ = 1) |
| III. symmetrise | A6 (Lagrange residue) + A7/A8 (q-Macdonald, Eulerian convolution) | H3 (same A6 at τ = 1; mirror symmetric) |
| IV. geometry | genus localisation on (ℙ¹)^m × Fl, fibres, boundary strata | Sym-B/D + H6 (shift x = y + a) + Part C |

The only τ-dependence of the whole argument is in the pair factor f and in the replacement of the additive group law
(M) by the Eulerian convolution A8: this is the "q-deformation of the flag proof" asked for in gap (b).

### Part C: the boundary weight (gap (d))

**C1. Identity (PROVED; boundary_adams.py).** With g(z) = z/(1+z),

    c(1 + 2x)/(1 + cx) = 2 g(cx)/g(2x),
    ∏_{a<b} (1 + x_a + x_b)/(x_a + x_b) · ∏_a c(1 + 2x_a)/(1 + c x_a) = 2^k e_g(ψ^c S^∨) / e_g(Sym² S^∨).

(Roots of Sym²S^∨ = {x_a + x_b, a < b} ∪ {2x_a} = roots of Λ²S^∨ ∪ roots of ψ²S^∨; ψ² = Sym² − Λ².)

**Reading.** The mirror (Λ²) and the boundary weight together are the type-C positive roots (short x_a + x_b, long
2x_a) in the denominator, with an insertion e_g(ψ^c S^∨) in the numerator. At c = 2 the insertion cancels the long
roots and leaves the Lagrangian excess Λ²S^∨: this is why c = 2 is the symmetric-matrix point. The bond position d is
the insertion e_g(S^∨)^d = e_g(ψ^1 S^∨)^d. So the reservoir rate and the bond position are the same kind of datum:
Euler classes of Adams operations of the tautological bundle, e_g(ψ^c S^∨ ⊕ (ψ^1 S^∨)^{⊕d}) / e_g(ψ² S^∨).
Heuristic (not a statement about W: λ below is a Chern root, not a line bundle on W): for c/2 = c′ ∈ ℤ_{≥1} the multiplier c′(1 + λ)/(1 + c′λ), λ = 2x, is the Euler-characteristic multiplier of a c′-fold cyclic
cover branched along a divisor of class c′λ (χ(Z′) = c′χ(Z ∖ D) + χ(D)); so integer c/2 is "branched cover of the
long-root divisor", and c ∉ 2ℤ is its motivic interpolation c′[Z ∖ D] + [D].

**C2. Theorem (U_C) for every c (PROVED\* modulo H6; VERIFIED).** For every c > 0:

    Σ_m (t^m/m!) ∫_{W^sym_k(m)} c(TW) ∏_b Φ_c(x_b) = e^{2t} 2^{−k} H_k(t; c, 0),     Φ_c(x) = g(cx)/g(2x),

i.e. the half-line kernel at rate c is the Euler characteristic of the Lagrangian incidence twisted by the
tautological class ∏Φ_c(x_b) = e_g(ψ^cS^∨)/e_g(ψ²S^∨) (a power series in the Chern classes of S^∨).
**Lemma Sym-D_F (PROVED; extends Sym-D, not H6).** Let F(x_1..x_k) be a symmetric power series (a characteristic
class of S^∨) and F̃ any equivariant lift of it, analytic near x = 0 and a = 0. Then
∫_{W^sym_k(m)} c(TW) F(S^∨) = CT_a (1/k!) Res_{x=0}[V(x) ∏_{b<c}(1 + x_b + x_c − 2a)/(x_b + x_c − 2a) Ψ(x; a)^m F̃(x; a)].
*Proof.* Sym-B expresses the integral as ∫_{(ℙ¹)^m × Gr} c(T)c(Λ²S^∨)/c(E)·Φ_0^*[Z]·F(S^∨); the localisation and the
residue derivation of Sym-D are linear in the inserted class. The equivariant integral of an equivariant lift is a
power series in a whose constant term is the ordinary integral, so CT_a extracts it for every lift. ∎
*Which lift.* Sym-D's equivariant roots of S^∨ are y_b = x_b − a; the natural lift ∏Φ_c(x_b − a) is a-free. The lift
∏Φ_c(x_b) (the class of S^∨ ⊗ ℂ_a) is equally valid, has the same CT_a, and is the one used in
boundary_twisted_check.py.

*Proof of C2.* By Sym-D_F with F = ∏Φ_c, the left side is the Sym-D residue with the extra factor. Run H6 with it:
with x_b = y_b + a, Φ_c(y_b + a) is analytic in (a, y) near 0, since its only pole is x = −1/c. At the crossed pole
y_j = −y_l (y_l near −a), Φ_c(x_j) is evaluated near x_j = 2a, where it is analytic. So steps 1–3 of H6 go through
unchanged, provided the radii also satisfy R_1 + |a| < 1/c (a c-dependent but harmless constraint for fixed c). They
give the nested form with ∏Φ_c(y_b). By C1, this is 2^{−k} times Theorem F's integrand in the x-variables, with
boundary weight c(1+2x)/(1+cx); that form of F is D7's (RANK_PROOF_RESEARCH.md), Theorem F itself being stated in ξ
with w_c(ξ). The factor e^{2t} is the
compact-vs-generating normalisation (2 + Σε)^m ↔ e^{t(2+Σε)}. ∎
VERIFIED (boundary_twisted_check.py: twisted Sym-D with insertion vs Theorem F's nested residue, exact):
k = 1, m ≤ 7 and k = 2, m ≤ 6, for c = 1, 3, 1/2, 2 (all equal; e.g. k = 1, c = 1/2, m = 7: 19079/256).
For the interior bond (empty start) the same argument with the extra factor e_g(S^∨)^d = ∏ g(x_b)^d (analytic at
x = 2a) gives (U_C) with d. Status: argument as for d = 0, NOT CHECKED (D3 at c = 2 passed the blind test).

Remarks.
- (U_C) is an equality of numbers attached to a smooth projective variety; for c ≠ 2 it is a twisted Euler
  characteristic, not the χ of a stratum, so the "law = χ of corank strata" form holds only at c = 2.
- Prediction (HYPOTHESIS, untested): for half-line ASEP the same root structure with g_y, i.e. mirror 1/g_y(x_a+x_b)
  and boundary 2 g_y(c x)/g_y(2x) in the χ_y calculus.

---------------------------------------------------------------------------------------------------------------------

## 3. Files (paper_dgz/unified/)

| file | checks |
|---|---|
| dual_check2.py | A1: the hole duality, dual rates (τ, 1) unique; particle variants have no ASEP dual (fixed: now runs) |
| cp_hecke_check.py | CP: inversion symmetry of rainbow ASEP, n ≤ 5 |
| REVIEW_U_AC.md, review_u/ | referee report and the referee's own checks |
| dual_contour_check.py | A5 vs the dual generator (k = 2, 3) |
| asep_chain_check.py | (U_A') for N = 1, a = 0 vs the ASEP generator |
| asep_flags_check.py | A6, A7, (U_A') for N = 2 and a = 1, 2 vs the generator |
| qband_identity.py, qband3_identity.py | A4_2 (N ≤ 6), A4_3 (N ≤ 5) |
| mobius.py | A9 |
| boundary_adams.py | C1 |
| boundary_twisted_check.py (+ .log) | C2 |

## 4. What remains open
- Parts A and C have had one referee pass (REVIEW_U_AC.md: no mathematical error; the 11 requested fixes are made).
  C2 still depends on H6 (review 5 pending).
- The χ_y-flag geometry (F1–F4 with χ_y) is by reference to the τ = 1 argument, not rewritten.
- Literature references for colour–position symmetry to be confirmed by Литература (our proof does not use them).
- Type C at τ ≠ 1 (half-line ASEP): HYPOTHESIS above; would need a type-C hole duality with a boundary.
- Interior bonds with an equilibrium start on the half-line (k ≥ 2), the segment (other session), elliptic genus.
