# REVIEW 4: HALF-LINE THEOREM (F) (independent referee, 2026-12-12)

Object: RANK_PROOF_RESEARCH.md, section "## HALF-LINE THEOREM (F): exact current of SSEP on the half-line with a
reservoir. PROOF", up to (not including) "### Addenda from the third review".

Method: every step redone by hand; the algebra redone with sympy; the formulas tested with my own code
(review4_scripts/, nothing taken from halfline_*.py; those were read and run only afterwards, for comparison).
The sealed files in coord/lit and BLIND_TEST_RESULTS.md were not opened. No existing file was edited.

**Scope note.** The file was changed while I was working (timestamp 00:30): H1, H2, H3 and the statement
appear unchanged (same line numbers, same text on re-reading), but the third bullet of H4 was rewritten and two subsections were added,
"H5. Precedents and an independent check" and "H6. PROOF of Conjecture (H)". **H5 and H6 are NOT covered by this
review** (H6 is a separate theorem that rests on Sym-D). From the new H4 bullet I checked two things, see section 7.

## 0. Verdict

**No error found. The theorem is correct as stated and the proof is complete up to five short sentences.**

| Step | Verdict | Remark |
|---|---|---|
| Statement (i), (ii), (iii), Warning | OK | the Warning should read "0 < rho_b < 1" (R1) |
| Admissible radii, independence of the choice | OK | constants sufficient, none wrong (section 3) |
| H1 reduction, (i) | OK, GAP G1 (one sentence) | finite blocks |
| H1 time reversal, (ii) | OK | |
| H2.0 (a), (b), (c) | OK | hand + sympy |
| H2.0 (d) | OK | valid for the moduli <= 1/4 that occur (R2) |
| H2.1 free equation | OK | |
| H2.2 exclusion condition | OK, GAPs G2, G3 | R for i = 1; the radii after the renaming |
| H2.3 boundary condition | OK | pole list, residue -2, sign all correct |
| H2.4 initial condition | OK | |
| H2.5 uniqueness | OK | system closed; corner cases checked |
| H3 sum over x | OK | |
| H3 (1) J(sigma) = J(id) | OK, GAPs G3, G4 | same contour sentence; the pair's own f; notation |
| H3 (2) and use of (star) | OK | relabelling a -> k+1-a is right |
| "(iii) is the formula of D7" | OK | factor by factor, sympy |

Numerics (all exact rational arithmetic unless said otherwise), **0 mismatches everywhere**:

| Test | compared | of which nonzero | mismatches |
|---|---|---|---|
| H2: n![t^n] nested formula vs (L^n 1_empty)(x), k = 1..4, c in {1, 2, 3, 1/2} | 3244 | 1748 | 0 |
| H2 as an identity in c (10 values of c, n <= 9, so all c up to t^9), k <= 3 | 1800 | | 0 |
| exclusion / boundary / initial identities of steps 2, 3, 4, arbitrary arguments | 72 + 72 + 72 | | 0 |
| (iii) vs generator sums, k = 1..4, d = 0, 1, 2, same four c | 732 | 396 | 0 |
| J(sigma) for all sigma in S_2, S_3, S_4 vs generator sums | 2000 | 616 | 0 |
| H1 (i): tilted generator of the full process vs sum_k omega^k h_k | 70 | | 0 |
| H1 (ii): E[C(N^(d), k)] from the empty state vs rho_a^k h_k(d) | 450 | | 0 |
| author's halfline_nested.compute vs my generator sums (afterwards) | 435 | 265 | 0 |
| extra: H2 with the variables on the nested circles in any order, k = 2, 3 (section 3) | 2008 | | 0 |
| extra: the k = 1 formula K_1 of the new H4 bullet, d = 1, 2, 3 (section 7) | 156 | | 0 |

## 1. What was checked, step by step

Notation as in the text. I write s = 1/xi; then mu is s -> 2 - s, which makes all pole statements transparent:
m(xi_a, xi_b) = 0 iff 1/xi_b = 2 - 1/xi_a, and f(u, v) = 0 iff u = 1/(2 - v), so f(u, v) != 0 whenever
|u| < 1/3 and |v| <= 1.

### Statement
- (i), (ii), (iii): consistent with each other and with the proof. Tested directly (section 4, T5, T6, T3).
- "(iii) in x = xi/(1 - xi) is the formula of D7": checked factor by factor (sympy):
  (xi_b - xi_a)/f(xi_a, xi_b) = (x_b - x_a)/(1 + x_b - x_a), (1 - xi_a xi_b)/m = (1 + x_a + x_b)/(x_a + x_b),
  w_c/(1 - xi) dxi = c(1 + 2x)/(1 + cx) dx, eps = 1/(x(1 + x)). Nested contours = nested residues at 0 with the last
  variable innermost, because the residue at xi_k = 0 only creates the denominators xi_a and 1 - 2 xi_a
  (m(xi_a, 0) = xi_a, f(0, xi_a) = 1, f(xi_a, 0) = 1 - 2 xi_a), which have no zero on or between the contours
  except 0. OK.
- **R1 (Warning).** The warning is right for 0 < rho_b < 1: given the clocks,
  E[e^{lam Q^(d)}] = (1 + omega)^A (1 + omega')^B, A = new labels at sites > d, B = original labels from 1..d that sit
  at sites > d, omega' = rho_b(1 - rho_b)(e^lam + e^-lam - 2). For rho_b = 1, omega' = 0 and a single omega works again
  (particle-hole symmetry; confirmed numerically). So write "0 < rho_b < 1" instead of "rho_b > 0". Not an error in
  the theorem: (ii) is stated for rho_b = 0 only. Numerical confirmation that two parameter sets with the same omega
  and c give different laws for d = 1: r4_test_H1.log, part (w).

### H1 (reduction)
- The resampling clock gives injection c rho_a = alpha and removal c(1 - rho_a) = gamma. A ring that does not change
  the content changes Q by (new - old) = 0, so Q_t = sum over rings of (new content - old content)
  = sum over new labels present at t of their content - sum over original labels killed by t of eta_0. OK.
- Conditional expectation: contents are independent of the clocks, new ones Bernoulli(rho_a), original ones
  Bernoulli(rho_b); the two sets have M_t elements each. So E[e^{lam Q_t} | clocks] = (1 + omega)^{M_t}. OK.
- M_t <= number of boundary rings (Poisson(ct)), so E[C(M_t, k)] <= (ct)^k/k!, the series in omega converges for all
  complex omega and may be exchanged with E (domination by (1 + |omega|)^{Poisson(ct)}). OK.
- E[C(M_t, k)] = sum over k-subsets A of P(all labels of A killed by t) = sum_A G_k(A; t). OK (Tonelli).
- **GAP G1.** "The sites are in bijection with the labels present" is used on an infinite lattice, where "N = N" is
  not an argument. Sentence to add: *"For fixed t, a.s. some bond (y, y+1) has no ring in [0, t]; the labels to the
  right of it are then original and are never killed, and the sites 1..y are in bijection with the labels they carry
  at time t, so (original labels killed) = (new labels present). The same remark makes the graphical construction on the
  half-line well defined."* (It is the sentence of the "Setting" paragraph of the Z-section.)
- Time reversal for (ii): the label at (y, t) is new iff the backward path from (y, t) meets a boundary ring while at
  site 1; under s -> t - s (which preserves the law of the clocks) this is the event that the original label started
  at y is killed by t, simultaneously for all y. Hence the set of sites > d carrying a new label has the law of the
  set of original labels from sites > d that are killed, and with rho_b = 0 the particle number is a rho_a-thinning
  of it: E[C(N^(d), k)] = rho_a^k sum_{d < x_1 < ... < x_k} G_k(x; t). OK. (For d = 0 the equality is pathwise, for
  d >= 1 only in law; the text says "has the law of", which is right.)

### H2.0 facts
- (a), (b), (c): every identity redone by hand and by sympy, including the two mixed products. OK.
  Also 1/mu(xi) = 2 - 1/xi.
- (d): |mu(xi)| = |xi|/|1 - 2xi| lies in [(2/3)|xi|, 2|xi|] exactly when |xi| <= 1/4 (**R2**: say so; all moduli
  that occur, including R of step 2, are <= 1/4). Zeros of f(xi_b, xi_a): xi_a = 2 - 1/xi_b, modulus >= 1/r_b -
  2 >= 1/(2 r_b) for r_b <= 1/4. Zeros of f(xi_a, xi_b): xi_a = 1/(2 - xi_b), modulus >= 1/3. Poles of w_c: 1 and
  -1/(c-1). OK.
- Independence of the admissible choice: on every admissible torus the integrand is analytic (the only candidates
  are xi_b = mu(xi_a), a < b, of modulus >= (2/3) r_a > r_a/4 >= r_b), and the admissible set is convex in the
  variables log r_a. OK.

### H2.1 free equation
OK (differentiation under the integral on a compact torus).

### H2.2 exclusion condition
- The combination is (xi_i xi_{i+1})^{x-1} f(xi_{i+1}, xi_i) (sympy); it cancels the f of P(xi_i, xi_{i+1}); the rest
  is antisymmetric (third variables enter through P(xi_a, xi_i)P(xi_a, xi_{i+1}) or P(xi_i, xi_b)P(xi_{i+1}, xi_b),
  both symmetric). OK.
- Poles of A in xi_{i+1} with r_{i+1} <= |xi_{i+1}| <= R: mu(xi_i), modulus in [(2/3) r_i, 2 r_i]: crossed.
  mu(xi_a), a < i: modulus >= (2/3) r_{i-1} > R: not crossed. mu(xi_b), b > i+1: modulus <= 2 r_{i+2} <= r_{i+1}/2:
  inside the inner circle. f-zeros: need a modulus >= 1/3. w_c: R < (2/3) r_{i-1} < 1/(3|c-1|). OK.
- Residue: Res_{xi_{i+1} = mu} 1/m = 1/(1 - 2 xi_i) (sympy). Analytic in |xi_i| <= r_i:
  (xi_i mu)^{x-1} needs x >= 1 (this is where x >= 1 is used; at x = 0 the identity is false, see T2);
  the exponent is -2t(1 - xi_i)^2/(1 - 2 xi_i); the third-variable products are those of (c), whose f's have both
  arguments of modulus < 1/4; w_c(mu(xi_i)) has its poles at xi_i = 1 and xi_i = 1/(c+1) (sympy), and
  |mu(xi_i)| <= 2 r_i < 1/|c-1|. OK. (This is the only place where 1/(2|c-1|) rather than 1/|c-1| is needed,
  together with G2.)
- Sign: J = J_moved - int Res, J_moved = -J, so 2J = -int Res = 0. OK.
- **GAP G2 (i = 1).** "2 r_i < R < (2/3) r_{i-1}" has no meaning for i = 1. Sentence to add: *"For i = 1 take
  2 r_1 < R < min(1/4, 1/|c-1|); this interval is not empty by the bound on r_1."* (Then R is below the poles of
  w_c and the bounds of (d) hold on |xi| = R. This is exactly what the constants 1/8 and 1/(2|c-1|) are for.)
- **GAP G3 (the renamed integral).** After the renaming the pair has radii (R, r_i); the sequence
  (.., r_{i-1}, R, r_i, r_{i+2}, ..) is not admissible in the sense of the definition (ratios 2/3 and 1/2 instead of
  1/4), so "independent of the admissible choice" does not literally give "= the original one". Sentence to add:
  *"The integral of A over |xi_i| = rho, |xi_{i+1}| = rho' is the same for (rho, rho') = (R, r_i) and (r_i, r_{i+1}):
  shrink rho' from r_i to r_{i+1} (the pole mu(xi_i) has modulus >= (2/3) R > r_i, the poles mu(xi_b), b > i+1, have
  modulus <= 2 r_{i+2} < r_{i+1}), then rho from R to r_i (the pole mu(xi_{i+1}) has modulus <= 2 r_{i+1} < r_i, the
  poles mu(xi_a), a < i, have modulus >= (2/3) r_{i-1} > R)."* Alternatively define admissible by
  1/r_{a+1} > 1/r_a + 2 and 1/r_1 > max(3, |c-1|) (a convex set in the variables 1/r_a on which the integrand is
  analytic; it contains all the tori used) and keep the stronger constants only where an R must be inserted.

### H2.3 boundary condition
- w_c(xi)(1/xi + c - 1) = c theta(xi): OK. This cancels the pole -1/(c-1) of w_c, which for c > 2 lies in the annulus;
  Omega does not have it.
- iota-invariance: P(1/xi_1, xi_b) = P(xi_1, xi_b) by (b); theta(1/xi) d(1/xi) = theta(xi) dxi; eps(1/xi) = eps(xi).
  OK (sympy).
- Poles of Omega in r_1 <= |xi_1| <= 1/r_1: theta gives only xi_1 = 1 (0 is outside, -1 is a zero);
  m(xi_1, xi_b) = 0 at mu(xi_b), modulus <= 2 r_2 <= r_1/2; f(xi_b, xi_1) = 0 at 1/mu(xi_b), modulus >= 2/r_1;
  e^{t eps} has no singularity in C^*. So only xi_1 = 1, a simple pole, with P(1, xi_b) = 1. OK.
- Res_{xi_1 = 1} theta = -2 (sympy). oint_{1/r_1} - oint_{r_1} = 2 pi i Res and oint_{r_1} = -oint_{1/r_1} give
  I = -(1/2)(-2) = 1. Sign OK.
- The remaining integral is Phi_{k-1}(x_2, .., x_k) with the radii (r_2, .., r_k), which are admissible. OK.
  The identity holds for all integers x_2, .., x_k (ordered or not); only the chamber case is used.

### H2.4 initial condition
OK. In the disc of radius r_k around 0: xi_k^{x_k - 1} needs x_k >= 1; mu(xi_a) has modulus at least (2/3) r_a,
which is at least (8/3) r_k; the zeros of f(xi_k, xi_a) are near 1/2; w_c is analytic.

### H2.5 uniqueness
- The system is closed. For x in the chamber, free right-hand side minus L Phi equals
  sum over adjacent pairs (x_{i+1} = x_i + 1) of [Phi(x + e_i) + Phi(x - e_{i+1}) - 2 Phi(x)]
  + 1{x_1 = 1} [Phi_k(0, x_2, ..) + (c-1) Phi_k(1, x_2, ..) - c Phi_{k-1}(x_2, ..)].
  The first brackets are exclusion conditions at position x_i >= 1 with the other coordinates in the chamber
  (step 2 allows arbitrary other coordinates); the last is step 3 with x_2 >= 2. Nothing else occurs: no value
  Phi(0, 1, ..) and no exclusion condition at position 0 is ever needed.
- Corner x_1 = 1, x_2 = 2: the forbidden terms are Phi(2, 2, ..) and Phi(1, 1, ..) (exclusion at x = 1, allowed) and
  the term Phi(0, 2, ..) is removed by the boundary condition with x_2 = 2; the two conditions use disjoint terms. OK.
- Three adjacent particles (x, x+1, x+2): pair (1,2) uses Phi(x+1, x+1, x+2) and Phi(x, x, x+2), pair (2,3) uses
  Phi(x, x+2, x+2) and Phi(x, x+1, x+1); disjoint, each is an instance of step 2. Written out for (1, 2, 3):
  free = c(Phi_2(2,3) - Phi) + (Phi(1,2,4) - Phi) = L Phi. OK.
- L is bounded on bounded functions of sets of size <= k (rates <= 2k + c), u = P(all absorbed by t) solves the
  backward equation with u(empty) = 1, u(A, 0) = 0, and Phi_j is bounded on the chamber uniformly for t in compact
  sets. Gronwall. OK.

### H3
- Geometric sum: x_a = d + a + n_1 + .. + n_a gives (prod xi_a)^d prod xi_a^{a-1} prod_j (xi_j..xi_k)^{n_j}. OK;
  uniform convergence on the torus allows the exchange with the integral.
- (1): same contour move as in step 2 (same pole list: the m-poles do not depend on the order of the arguments,
  and every f needs a modulus >= 1/3). The residue at xi_{i+1} = mu(xi_i) is analytic in |xi_i| <= r_i for every
  sigma: a third variable sits before both, after both, or between the two in the argument list of U, which are
  exactly the four products of (c); g(sigma xi) contributes non-negative powers, 1/(1 - products of modulus < 1),
  w_c(xi_i) w_c(mu) and the combined exponential. OK. Needs the sentence of G3, and:
- **GAP G4 (two remarks to add in (1)).** (i) Unlike in step 2 the f of the pair itself is not cancelled; at
  xi_{i+1} = mu(xi_i) it is f(mu, xi_i) = (1 - xi_i^2)/(1 - 2 xi_i) or f(xi_i, mu) = (1 - xi_i)(1 - 3 xi_i)/(1 - 2 xi_i)
  (sympy), which do not vanish for |xi_i| < 1/3. (ii) Notation: the permutation compared with sigma must exchange
  the two variables with neighbouring radii, i.e. U(sigma xi) with xi_i <-> xi_{i+1}. In the index notation
  xi_sigma(a) of (2) this is s_i sigma, not sigma s_i (which would exchange the variables xi_sigma(i), xi_sigma(i+1),
  whose radii are not neighbours). These moves generate S_k, so the conclusion is unchanged.
- (2): the mirror factors are symmetric. Under a -> k+1-a the remaining sum becomes
  sum_sigma prod_{i<j} (xi_s(j) - xi_s(i))/f(xi_s(i), xi_s(j)) prod_i xi_s(i)^{k-i} / prod_i (1 - xi_s(1)..xi_s(i)),
  which is the symmetrised H of S3, and (star) gives prod_{a != b} (xi_b - xi_a)/f(xi_a, xi_b) / prod (1 - xi_a).
  Relabelling OK. I also checked the identity in the H3 form directly: symbolically for k = 1, 2, 3 and at three
  rational points for k = 4.

## 2. List of gaps (all presentational; sentences supplied above)

- G1 (H1): finite-block sentence for the bijection and for the construction on the infinite half-line.
- G2 (H2.2, i = 1): range of R, 2 r_1 < R < min(1/4, 1/|c-1|).
- G3 (H2.2 and H3(1)): the radii after the renaming are not admissible by the letter; one sentence of deformation.
- G4 (H3(1)): the uncancelled f of the pair; s_i sigma versus sigma s_i.
- R1: Warning: "0 < rho_b < 1". R2: (d) holds for |xi| <= 1/4.

## 3. Radii bookkeeping

Stated: r_1 < min(1/8, 1/(2|c-1|)), r_{a+1} <= r_a/4. **These are sufficient for every claim; no constant is wrong.**

Claim: what it needs; what the stated bounds give.

- (d), (2/3)|xi| <= |mu(xi)| <= 2|xi|: needs |xi| <= 1/4; all radii are < 1/8 and R < 1/4.
- Integrand analytic on the torus: needs 1/r_b > 1/r_a + 2 for a < b and r_1 < min(1/3, 1/|c-1|);
  have r_b <= r_a/4 with r_a < 1/8.
- Step 2, R exists, i >= 2: needs 2 r_i < (2/3) r_{i-1}; have r_i <= r_{i-1}/4.
- Step 2, R exists, i = 1: needs 2 r_1 < min(1/4, 1/|c-1|); have r_1 < min(1/8, 1/(2|c-1|)) (see G2).
- Step 2 and H3(1), w_c(mu(xi_i)) analytic in the disc: needs 2 r_i < 1/|c-1|; have r_1 < 1/(2|c-1|).
- Step 3, mu(xi_b) inside the circle r_1 and 1/mu(xi_b) outside the circle 1/r_1: needs 2 r_2 < r_1; have r_2 <= r_1/4.
- Step 4, mu(xi_a) outside the disc of radius r_k: needs r_k < (2/3) r_a; have r_k <= r_a/4.

A ratio < 1/3 would do everywhere; 1/4 is safe. For the formula itself (not the proof) the weaker condition
1/r_{a+1} > 1/r_a + 2, r_1 < min(1/3, 1/|c-1|) is enough (confirmed by quadrature: k = 2 with r = (0.10, 0.05) and
(0.10, 0.075); k = 3 with r = (0.11, 0.07, 0.045); c = 9 with r_1 = 0.10, between 1/(2|c-1|) and 1/|c-1|).
Outside it the value changes: r = (0.10, 0.095), equal radii, or r_1 = 0.2 > 1/|c-1| for c = 9 (r4_quadrature.log).

Side observation (not needed for the proof). The argument of H3(1) applies to the integrand of H2 itself: when
the radii of two neighbouring circles are exchanged, the residue at xi_j = mu(xi_i) carries the power
xi_i^{x_i + x_j - 1} (the factor xi_i - mu(xi_i) contributes one power) and is analytic as soon as x_i + x_j >= 1.
So for arguments x_a >= 1 the value does not depend on which variable sits on which of the nested circles; only the
separation of the radii matters. Checked exactly: all 2 (k = 2, n <= 13) and all 6 (k = 3, n <= 12) assignments
give the generator values (2008 comparisons, r4_extra.log, part A); by quadrature for k = 2, also at x = (0, 2) and
(0, 1). The order does matter when some x_i + x_j <= 0, e.g. at x = (0, 0), (-1, 1), (-1, 0) (r4_quadrature.log,
r4_extra.log). The convention "xi_1 on the outer contour" (H5) is therefore what the proofs of steps 3 and 4 use as
written, but the final formula for G_k is insensitive to it.

## 4. Numerical tests (own code, review4_scripts/)

Generator side: v_n(A) = (L^n 1_empty)(A) by memoised recursion in exact rationals (L = exclusion on {1, 2, ..} with
absorption from site 1 at rate c; v_n(A) = 0 if sum(A) > n). Formula side: nested residues by exact iterated
Laurent expansion in the xi-variables, |xi_k| << ... << |xi_1|: 1/m(xi_a, xi_b) in powers of xi_b/xi_a,
1/f in powers of the inner variable; truncation by the tail sums e_m + .. + e_k, which is exact because every
factor has non-negative tail sums (checked: same coefficients with a slack of 2). The one-variable integrals are
phi(y; t) = oint xi^{y-1} w_c e^{t eps} = sum_n t^n/n! [xi^{n-y}] w_c(xi)(1 - xi)^{2n}. The expansions were checked
against the closed forms in floating point. Every script runs in under one minute.

- **T1 (decisive, r4_test_H2.py).** n![t^n] of the H2 formula vs v_n(x), c in {1, 2, 3, 1/2}:
  k = 1, 8 positions, n <= 20; k = 2, 14 positions, n <= 18; k = 3, 16 positions, n <= 16 (including (1,2,3), (2,3,4),
  (3,4,5), (1,2,x), (1,5,6)); k = 4, 7 positions, n <= 14. 3244 comparisons, 1748 with a nonzero value, 0 mismatches.
  Sample: k = 3, c = 2, x = (1,2,3), n = 6..16: 16, -280, 3104, -28320, 234368, -1843688, 14133520, -107019744,
  806344784, -6069431080, 45740809728 (16 = 2 shortest histories times c^3).
  Identity in c: both sides are polynomials in c of degree <= n; equality at 10 values of c for n <= 9 (1800
  comparisons, k <= 3, six positions each) proves the identity for all c up to order t^9 at those positions.
- **T2 (steps 2, 3, 4 separately).** With Phi_k evaluated at arbitrary integer arguments, mod t^10, random draws
  (some repeated): 72 exclusion identities (x in 1..3, other coordinate random in 1..4, k = 2, 3, both pairs),
  72 boundary identities (k = 1, 2, 3, other coordinates random, also unordered), 72 initial conditions (other
  coordinates also <= 0): 0 failures.
  At x = 0 the exclusion combination is not zero (4, -8, 16, .. for k = 2, c = 2), as the proof predicts.
- **T3 (formula (iii), r4_test_H3.py part A).** n![t^n] H_k(t; c, d) from (iii) vs sum of v_n(x) over
  d < x_1 < .. < x_k: k = 1 (n <= 16), 2 (n <= 15), 3 (n <= 14), 4 (n <= 12), d = 0, 1, 2, four values of c:
  732 comparisons, 396 nonzero, 0 mismatches. (For k = 4 only d = 0 has nonzero coefficients in this range.)
  Samples: n![t^n] H_2(t; 2, 0), n = 3..10: 4, -24, 108, -424, 1496, -4624, 10876, -2952;
  n![t^n] H_3(t; 1, 1), n = 9..14: 12, -252, 3168, -31174, 265902, -2069743.
- **T4 (H3(1), part B).** Nested residue of the unsymmetrised U(sigma xi) with the nesting of the contours fixed,
  for all sigma in S_2 (n <= 13, d = 0, 1), S_3 (n <= 12, d = 0, 1), S_4 (n <= 11, d = 0), four values of c: every
  J(sigma) equals the generator sum. 2000 comparisons, 0 mismatches.
- **T5 (H1 (i), r4_test_H1.py).** Taylor coefficients of E[z^{Q_t}] from the tilted generator of the full process
  on a segment (exact for order n <= number of sites; checked with two segment sizes), 7 parameter sets
  (alpha, gamma, rho_b, z), including alpha = 0, gamma = 0, rho_b = 0, rho_b = 1, z < 0, n <= 9, against
  sum_k omega^k h_k(n) with h_k from my generator sums: 70 comparisons, 0 mismatches.
- **T6 (H1 (ii)).** n![t^n] E_empty[C(N^(d)_t, k)] from the full process vs rho_a^k h_k(n; d), 5 pairs (alpha, gamma),
  d = 0, 1, 2, k = 1, 2, 3, n <= 9: 450 comparisons, 0 mismatches. This tests the time-reversal claim.
- **T7 (contour integral itself, floating point).** Trapezoid rule on the circles against the exact series:
  k = 2 with radii admissible in the sense of the text, 5 parameter sets (c = 2, 1/2, 9), absolute difference
  <= 4e-16, relative <= 1e-13 (r4_quadrature.log);
  k = 3 with weakly admissible radii (the radii of the text overflow double precision), 4 parameter sets, 3 choices
  of radii each, relative difference <= 1.1e-14 (r4_quadrature_k3.log).
- **T8 (negative controls).** The test T1 rejects: no mirror factor, mirror factor inverted, P(xi_2, xi_1) in place of
  P(xi_1, xi_2) (with either sign), 1 + c xi in place of 1 + (c-1) xi in w_c, w_1 used for c = 2.
- **T9 (symbolic, r4_sympy_facts.py).** 31 identities: (a) 6, (b) 4, (c) 4, step 3: 4, step 2 and H3: 4, D7: 5,
  (star) in the H3 form: 4. All OK.
- **T10 (afterwards).** The author's halfline_nested.compute (formula (iii) in the x-variables, c formal) against my
  generator sums, k <= 3, d <= 2, five values of c: 435 comparisons, 265 nonzero, 0 mismatches. The author's code
  works in other variables and with another truncation, so this is also a check of "(iii) = D7".

## 5. Not checked

- H4: the novelty claims (no network), the equivalence with Conjecture (H) and the geometric statements of D5, D7.
  For the large-time remark I only checked k = 1 by quadrature: H_1(t; c, 0) = 2 sqrt(t/pi) + (1/2 - 1/c) + o(1)
  (r4_largetime_k1.log), which agrees with the first-order term 2 omega/sqrt(pi) of the quoted psi. Nothing beyond
  first order in omega.
- The proof of identity (star) (taken as given; the identity itself was rechecked as said).
- The author's scripts line by line (only their output was compared), the sealed data, BLIND_TEST_RESULTS.md.
- Numerics for k >= 5; k = 4 only to order t^14 (H2), t^12 ((iii), d = 0), t^11 (J(sigma)).
- H5 and H6 (added during the review, see the scope note and section 7), the Addenda section and everything
  outside the refereed section.

## 6. Files (review4_scripts/)

r4_lib.py (generator recursion, iterated Laurent series, weights), r4_sympy_facts.py, r4_test_H2.py, r4_test_H3.py,
r4_test_H1.py, r4_quadrature.py, r4_quadrature_k3.py, r4_negative_controls.py, r4_compare_author.py,
r4_largetime_k1.py, r4_extra.py, and one .log per script.

## 7. Text added to the section during the review

- H4, third bullet (interior bonds, rho_b > 0). The reduction E[e^{lam Q^(d)}] = E[(1 + omega_ab)^{A_R}
  (1 + omega_bb)^{A_L}], omega_bb = 4 rho_b(1 - rho_b) sinh^2(lam/2), is the formula I derived independently in R1
  (my omega' is omega_bb): OK by hand. It also shows that the Warning should say 0 < rho_b < 1. For the equilibrium
  start (rho_a = rho_b) omega_ab = omega_bb and the exponent is A_R + A_L = number of original labels from sites > d
  that are killed or sit at a site <= d at time t, so the coefficients are the K_k of the text: OK by hand.
- The k = 1 formula K_1 = H_1 + oint e^{t eps}(1 - xi^d)(1 + R xi^{d+1})/(1 - xi)^2 (with H_1 = H_1(t; c, d)):
  compared with my one-particle generator for c in {1, 2, 3, 1/2}, d = 1, 2, 3, n <= 12: 156 comparisons, 0
  mismatches; c = 1, d = 1 gives 1, -2, 6, -19, 62, -207 for n = 1..6 (r4_extra.log, part B). Numerical check only;
  I did not see a derivation in the text.
- H5 (precedents, literature) and H6 (proof of Conjecture (H) from Sym-D): not read critically, not checked.
  H6 uses Theorem (F) only through (ii) at d = 0, c = 2 and the formula (iii), which this review confirms.
