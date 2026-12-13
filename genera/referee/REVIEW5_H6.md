# REVIEW 5: H6, PROOF of Conjecture (H) (Sym-D residue = nested form of F at c = 2)

Referee 5 (independent; algebraic geometry, residue calculus, integrable probability), 2026-12-12.
Object: RANK_PROOF_RESEARCH.md, section H6 (lines 863-916), with Sym-D (640-663), Theorem F (706-812), D5, D7.
Code (all mine, none of the author's scripts imported): `paper_dgz/gen/review5_h6/`.

## Verdict

**PROVED. No error, no gap.** Every step is correct as stated. The fixes below are wording and precision only.
No crossed pole is left out. The "double zero cancels simple pole" step is valid for any nesting order. In fact a
single zero would already be enough. The limit a -> 0 commutes with taking residues, because the big contour does not
depend on a.

Scope: H6 assumes Sym-D (third referee, not re-checked here) and Theorem (F) (fourth referee). I checked the
reduction from H6 to (H) (the c = 2 link to F (iii)) numerically, not line by line.

## Step-by-step

**Shift.** With x_b = y_b + a: x_b - x_c = y_b - y_c and x_b + x_c - 2a = y_b + y_c, so V^sym(x; a) = V_nest(y).
Correct. Partial fractions: 1/((y+a)(1+y-a)) = (1/(1-2a)) [1/(y+a) - 1/(1+y-a)], so 1 - rho = lam*delta with
lam = 2a/(1-2a). Correct. Psi = 2 + (1/lam)(1 - prod(1 - lam*delta_b)) = 2 + sum_j (-lam)^{j-1} e_j(delta): correct.
This is a polynomial in the delta_b with coefficients polynomial in lam. At a = 0, delta = 1/y - 1/(1+y) = eps(y).
Remark: the shift is only bookkeeping. Big circles centred at x = 0 or x = a/2 give the same I(a), because the
singular set enclosed is the same. What matters is that the mirror pole of V^sym sits at x_b + x_c = 2a, exactly where
rho has its zero (see the corruption test).

**Key zero.** I factored it exactly: rhot(y) = (y - a)(y + a + 1) / ((y + a)(y + 1 - a)). So

    rhot(y) rhot(-y) = ((1 + a)^2 - y^2) / ((1 - a)^2 - y^2),

which is analytic for |y| < 1 - |a|. In particular it is analytic at y = +-a (sympy check in J_symbolic.log). The
statement is correct. The proof should print this closed form (Fix F1).

**Step 1 (I analytic at a = 0).** Gamma is fixed and independent of a. For |a| < min(R_k/2, 1/2) the integrand is
jointly continuous on Gamma x {|a| <= a_0} and holomorphic in a: delta has its poles at -a and a - 1, both off Gamma,
and lam is entire near 0. V_nest is a-free, and its mirror poles y_b = -y_c are not on Gamma because the R_b are
distinct. So I(a) is holomorphic on |a| < R_k/2 (differentiate under the integral sign, or use Morera), and
I(0) = NestedRes. Correct. This is the step that makes "a -> 0 commutes with residues" rigorous: no residue is
taken at a = 0 on an a-dependent contour.

**Step 2 (deformation), poles crossed.** The integrand is V_nest(y) times a polynomial in the delta(y_b). Its full
polar set is:
- y_b = -a and y_b = a - 1 (from Psi; Psi has no other poles: 1/lam does not occur in the expanded form);
- y_b + y_c = 0 (mirror);
- y_b - y_c = +-1 (bulk).

It has no poles at infinity that matter, because every contour stays in |y| <= R_1 << 1/2. So y = a - 1 and the bulk
poles never enter any disc that is used. When y_j shrinks inside |y_j| <= R_j, the only poles inside are -a and -y_l
for l > j. The poles -y_c for c < j have |y_c| = R_c > R_j. The list in the text is complete.

The only conditions needed are: small radii r_b <= |a|/2 (so |x_b| < |a|, and r_l + r_{l'} < 2|a|), and
|a| + r_l < R_j (true because R_k > 2|a|). Each mirror pole -y_l is then simple: Psi is regular there, and -y_l differs
from -y_{l'} on circles of different radii.

**J_l = 0.** At y_j = -y_l the residue is (1 + 0) times the rest of the integrand. I checked each listed factor:
- Psi enters only through rhot(-y_l) rhot(y_l), which is regular by the key zero;
- the bulk pair (j, l) gives -4y_l^2/(1 - 4y_l^2);
- the mirror pair (j, l') gives (1 - y_l + y_{l'})/(y_{l'} - y_l);
- the mirror pair (l, l') has its pole at y_l = -y_{l'}, which is near +a and so outside the disc;
- the pairs with c < j have their poles near y_l = +-y_c, also outside the disc.

The pole at y_l = y_{l'} is cancelled by the bulk product (y_l - y_{l'})(y_{l'} - y_l). This is valid whichever of
l, l' is inner, because the cancellation is algebraic: it holds identically in y_{l'}, so the relative radii do not
matter. Fubini is legitimate, since the integrand is continuous on a compact torus.

In J_symbolic.py I computed Res_{y_1=-y_2}, Res_{y_1=-y_3} and Res_{y_2=-y_3} exactly for k = 3, m = 3. None of the
denominator factors vanishes at y_l = -a or at y_l = y_{l'}. If I drop ONE of the two bulk zeros, the residue is
still regular, so a simple zero already suffices.

After the k steps, all y_b lie on small circles. In x these form a polytorus |x_b| = r_b < |a| whose only enclosed
singularities are the coordinate hyperplanes. So I_small is the Sym-D residue, independent of the order and of the
radii. Correct.

**Step 3 (CT_a).** I_small(a) is the coefficient extraction at fixed a, which is a rational function R(a). The exact
computation (symD_exact.log) shows that its only pole is at a = 1/2; for example, for k = 1, m = 4,
R(a) = 4(64a^3 - 48a^2 + 24a - 3)/(2a - 1)^3. This agrees with step 2: R = I on 0 < |a| < R_k/2. Hence CT_a R = R(0)
= I(0). R(a) is NOT constant in a, so taking CT_a rather than "any a" is essential, and the proof does take CT_a.
Correct. The phrase "Laurent series in a" should be replaced by "rational function of a" (Fix F3).

## Independent checks

All my own code; exact arithmetic unless stated.

1. **Nested side exactly** (nested_exact.py, nested_exact.log). On the nested torus I used the coordinates y_1 and
   r_c = y_c/y_{c-1}. Every factor becomes a monomial times a unit power series, so the nested residue is one Taylor
   coefficient (Fractions). Results: (k, m) = (1,4) 12, (2,5) 7, (2,6) 18, (3,6) 2, all equal to the table. Fifteen
   cells in total match, including (2,10) = 890, (3,10) = 282 and (4,10) = 12.
2. **Sym-D side exactly, symbolic a** (symD_exact.py, symD_exact.log). Coefficient of prod x_b^{m-1} in
   V^sym (prod x_b Psi)^m over the field Q(a). CT_a R = 12, 7, 18, 2 (and (2,7) = 38, (3,7) = 0), equal to the table
   and to item 1. Every R(a) has denominator (2a - 1)^N, so it is regular at a = 0.
3. **Contours, mpmath, 30 digits** (contour_mp.py, contour_k12.log, contour_k3.log). The proof's I_big(a) on nested
   circles in y and I_small(a) on the small x-polytorus, at real and complex a:
   - |I_big - I_small| <= 7e-21 for k = 1, 2 (N = 64);
   - I_small agrees with the exact R(a) to about 1e-16; the residual comes from converting a to binary;
   - I(0) = 12.000, 7.000, 18.000 to 30 digits;
   - k = 3, m = 6 (N = 40): I(0) = 2.000; I_big(a) = I_small(a) = R(a) to about 2e-16 at a = 0.004 and at
     a = -0.003 + 0.002i (for example 2.10564492299593 at a = 0.004). The residual is the trapezoid error at N = 40.
4. **Link to Theorem F (iii) at c = 2** (F_link.py, F_link.log). I computed n![t^n] H_k(t; 2, 0) from the xi-form of
   (iii) on nested xi-circles: -40, 108, -424, 16 for (k, n) = (1,4), (2,5), (2,6), (3,6). These equal
   2^k e^sym_k(n), with e^sym_k(n) = sum_s C(n,s)(-2)^s chi(W^sym_k(n-s)). So "E^sym_k = 2^{-k} H_k(t; 2, 0)" holds
   on these cells.

## Corruption test

corrupt.log, contour_corrupt_sig_a.log, J_symbolic.log.

- **Mirror numerator on the nested side**, (kappa + y_b + y_c)/(y_b + y_c):

  | (k, m) | kappa = 1 | kappa = 2 | kappa = 0 | kappa = -1 | mirror factor deleted |
  |---|---|---|---|---|---|
  | (2, 5) | 7 | 14 | 0 | -7 | 0 |
  | (2, 6) | 18 | 12 | 24 | 30 | 24 |
  | (3, 6) | 2 | 16 | 0 | -2 | 0 |

  Every change is detected. For k = 1 there are no pairs, so this test is vacuous there, as it should be.
- **Wrong shift in the Sym-D pair factor**, denominator x_b + x_c - sig with sig != 2a:
  - sig = a: CT_a = 264 (table 7) for (2,5) and -4184 (table 18) for (2,6), and R(a) acquires poles a^{-1}, a^{-2}
    (and a^{-3});
  - sig = 3a: CT_a = 5032/729 and 350920/19683, also with poles at a = 0;
  - in the contours with sig = a, (2,5), a = 0.02: I_big = 6.59 but I_small = 15281.6, so the deformation fails;
  - symbolically, the mirror residue then has a pole (y_l + a)^3, because the key zero is lost.

  So the key zero is load-bearing and the check detects its loss.
- **Control predicted by the proof.** With sig = 2a but the numerator left unshifted (1 + x_b + x_c), CT_a is still
  7 and 18 and R(a) has no pole. This matches the proof's logic: J_l = 0 does not use the numerator, and at a = 0 the
  integrand is unchanged.

## Required fixes (wording and precision; none affects validity)

- **F1** (key zero): print the closed form rhot(y) rhot(-y) = ((1+a)^2 - y^2)/((1-a)^2 - y^2), which is regular for
  |y| < 1 - |a|.
- **F2** (step 2): state the radii conditions explicitly: r_b <= |a|/2 for all b, R_k > 2|a|, and R_1 < 1/4. Then
  add one sentence: "the integrand is V_nest times a polynomial in the delta(y_b); its singularities are
  y_b in {-a, a-1}, y_b = -y_c and y_b - y_c = +-1; all deformations stay in |y| <= R_1, so a - 1, the bulk poles and
  infinity never enter." Replace "double zero cancels" by "the bulk zero (y_l - y_{l'}) cancels"; one zero suffices.
- **F3** (step 3): replace "I_small is a Laurent series in a" by "I_small(a) = R(a) is a rational function of a
  (coefficient extraction); by 1-2 it equals I(a) on 0 < |a| < R_k/2, so it is regular at 0 and CT_a R = R(0) = I(0)".
  Also note that R(a) is not constant (example: k = 1, m = 4).
- **F4** (statement): V_nest is symmetric, so "x_k innermost" can be any nesting order. What matters is that the
  radii are strictly ordered; the ratio 1/3 is not needed.
- **F5** (numerical line in H6): "to 4-6 digits" can be upgraded. Exact R(a) and CT_a for (1,4), (2,5), (2,6), (3,6),
  (2,7), (3,7) and 30-digit contour agreement are in review5_h6/.
- **F6** (optional): remark that the shift x = y + a is bookkeeping, and that the essential coincidence is the mirror
  pole at x_b + x_c = 2a meeting the zero of rho at x = 2a. With the pole moved to x_b + x_c = a, the identity fails
  (corruption test).
