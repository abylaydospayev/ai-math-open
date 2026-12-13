# Referee report on Section 14 (Theorem E, open ASEP) of SEGMENT_THEOREMS.md

Referee: independent check, 2026-12-12. I read §14 (and §§10–11, REVIEW_D.md for the structure of the argument). All
code is my own, written from the definitions, and lives in `paper_dgz/segment/review_E/`. I did not run or reuse the
authors' scripts. Outputs are saved next to the scripts (`*.out`).

## Verdict

**The formula is correct. The derivations of the K-matrices, the Hamiltonian identity, the reference state and the
normalisation all check out, several of them now exactly. Lemma J_q is now PROVED for L <= 4 and partly proved for all
L. One statement about finite lam is wrong.**

1. **Formula.** mu_L(lam) = -sqrt(q) sinh^2(eta) q_1 agrees with the top eigenvalue of my own tilted generator.
   - Tested at 24 points: L = 2, 3, 4, q = 0.3 and 0.7, lam = ±0.3.
   - 21/24 agree to 4e-15 with plain Newton continuation. The other 3 agree to 4e-15 once (P) is imposed (item 3).
2. **Derivations.**
   - Reflection and dual reflection equations: exact, symbolic.
   - Hamiltonian identity, including c_0: exact and symbolic in r, all four rates and e^lam, for L = 1, 2, 3.
   - Reference-state eigenvalue A(u) + A(-u-eta): exact for L = 1..8.
   - Fusion, crossing and the scalar values t(0), t(i pi/2): exact, rational, for L = 1, 2.
   - X(0) = -c_L/4 and the formula for the leading coefficients c_k: exact.
3. **One claim is wrong: the finite-lam continuation (E5b, E6 third bullet, §13).** The plain T-Q system has spurious
   real solutions, with Q(i pi/2) = 0. They satisfy (F) but violate (P).
   - Such a branch crosses the physical branch on the real lam axis. Example: L = 2, q = 0.7, rates
     (1.902, 1.508, 0.676, 1.574), at lam* ≈ -0.0526.
   - Newton continuation follows the wrong branch after the crossing, whatever the step size (15 to 240 steps, and
     1e-5 near lam*).
   - Imposing (P) as an extra equation removes the problem in every case.
   - The "singularity of mu at 0.1 < |lam| < 0.25" for q = 1/2, rates (1, 1/2, 1/3, 1) is not a singularity of mu_L.
     At L = 4, 5 the top eigenvalue stays simple and isolated (gap >= 0.29) on the whole disk |lam| <= 0.3, and on
     circles up to |lam| = 0.5. The observed "singularity" is most likely a branch jump of this kind. I did not
     re-run the authors' circle continuation; in any case mu_L has no singularity there.
4. **Lemma J_q: much of the gap is closed.**
   - **(a) Closed form for L <= 4.** For L <= 4, det H has a closed factorised form whose only rate-dependent factor
     is a polynomial with **all coefficients positive**. This PROVES Lemma J_q for L <= 4, for every 0 < q < 1 and all
     positive rates (indeed nonnegative rates with c_L, c_R > 0).
   - **(b) Two faces, all L.** For every L, det H ≠ 0 on the two faces alpha = delta = 0 and beta = gamma = 0. There
     the Hessenberg matrix becomes triangular, and the diagonal has a closed form that never vanishes. Hence det H
     is not identically zero for any L.
   - **(c) Consequence.** Lemma J_q holds near those faces. All cumulant identities of Theorem E hold for every L at
     every physical parameter point, by a rationality argument. Only "the formal T-Q solution is unique" might fail,
     and only on a proper algebraic subset.
   - **Still open.** A proof that det H ≠ 0 at every physical point for L >= 5. A positivity conjecture is supported
     by L = 5 (three values of q) and L = 6 (q = 1/4).
   - **Bypass.** Simplicity of the eigenvalue plus analyticity does NOT bypass J_q (see below). The rationality
     argument (c) is a genuine partial bypass.

Recommended status: **Theorem E PROVED for L <= 4 (given the cited E2 identities). For all L, all cumulants are PROVED
(given E2). The uniqueness statement for all L rests on the positivity conjecture.** The finite-lam bullet must be
corrected.

## Checks (all own code, `review_E/`)

1. **Reflection equations (refl.py, exact Laurent identities in e^u, e^v, e^eta; eps, m12, m21 free).**
   - Verified: R = PRP; Yang–Baxter; R^{t1t2} = R; the reflection equation for K^-.
   - Also verified: Sklyanin's dual equation for K^+(u) = K(-u-eta)^T, written in its own form rather than reduced to
     the K^- equation.
   - Remark: K^T is K with m12 <-> m21, so the transpose in K^+ is a relabelling. Both K(-u-eta) and its transpose
     solve the dual equation. What is forced is the identification with the generator, checked next.
2. **Hamiltonian identity (ham_exact.py).**
   - Method: dual numbers at u = 0, exact, symbolic in r = sqrt q, alpha, gamma, delta, beta and E = e^lam.
   - Result for L = 1, 2, 3, with no numerics:
     - t(0) is scalar, equal to eps_- sinh^{2L}(eta) · 2 eps_+ cosh(eta);
     - U M(lam) U^{-1} = a t'(0) t(0)^{-1} + c_0, with a = (1-q)/4, U = diag(r^{Σ j n_j}), M[B,A] = rate(A -> B), and
       the stated c_0.
   - The other orderings (U^{-1} M U, U M^T U^{-1}) fail, so the conventions in E1 are the right ones.
   - This upgrades "VERIFIED, error 3e-10 from the finite difference" to an exact identity for L <= 3.
3. **Reference state (ref_state.py, exact, q = 1/4, z = e^u symbolic).**
   - Folding: I folded <phi| t(u) |empty> into my own 4×4 site matrices. The folded value equals the direct value,
     and <phi| t(u) = Lam <phi| on the full space (L <= 4).
   - Result: Lam_L(u) = A(u) + A(-u-eta), with A the E3 closed form, for **L = 1..8**.
   - Why this covers all L: Lam_L = Σ_i w_i lambda_i^L has at most four L-independent exponential channels. Agreement
     for eight consecutive L therefore forces w_mixed = 0 and the identity for all L. The E3 argument is correct.
   - Note: <phi|empty> = 1 is the normalisation used.
4. **Normalisation mu = -r sinh^2(eta) q_1.**
   - I re-derived it: Q'(0) = q_1 sinh eta, Q'(-eta) = -q_1 sinh eta, and A(-u-eta), S = O(u^{2L}) at u = 0. The
     identity 2a sinh eta = r sinh^2 eta = (1-q)^2/(4r) holds. The bracket a A'(0)/A(0) + c_0 vanishes because A
     does not depend on lam.
   - It is also confirmed numerically in item 6.
5. **Top coefficient, X, c_k (tq.py, check_ck.py, jq_triangular.py).**
   - LT and the closed-form X(lam) agree with a brute-force large-u evaluation (u = 20, 40 digits) to 1e-13.
   - X(0) = -c_L/4 holds exactly (rational, L = 2, 3).
   - Write Ā(zeta) = A(u), zeta = e^{2u+eta}, and let a_0, b_0 be the zeta^{L+2} coefficients of Ā(zeta) and
     Ā(1/zeta) at infinity. Then c_k = 4^{L+2}(q^k - 1)(a_0 - b_0 q^{-k}).
   - From the E4 constants: a_0 ∝ alpha·beta and b_0 ∝ gamma·delta, and **b_0/a_0 = rho = (gamma delta/(alpha
     beta)) q^{L-1} exactly**. So rho is derived, not "identified numerically". The common factor checks exactly
     (rational, L = 2, 3).
6. **Independent numerics (num_check.py, num_check_P.py).**
   - Setup:
     - own tilted generator (forward 1, backward q; left: alpha e^lam in, gamma e^{-lam} out; right: delta in, beta
       out);
     - own double-row transfer matrix;
     - own T-Q solver: 40-digit Gauss–Newton at 3(2L+3) complex sample points, continuation in lam from Q = 1.
   - Parameters: L = 2, 3, 4; q = 0.3, 0.7; two random rate sets each; lam = ±0.3.
   - Plain continuation: 21/24 agree to <= 4e-15.
     - In those 21, Lam_TQ(u) also equals the transfer-matrix eigenvalue on the top state (<= 1e-14), and the T-Q
       residual is <= 3e-27.
     - The 3 failures are explained by spurious branches (item 7).
   - With (P) added to the Newton system: **24/24 agree to <= 4e-15** (num_check_P.out).
7. **Spurious branches (scan_branch.py, scan_cross.py, spur.py, fix_P.py).**
   - Case: L = 2, q = 0.7, rates (1.902, 1.508, 0.676, 1.574).
   - Newton follows the physical branch to lam = -0.0525 to 10 digits. Between -0.0525 and -0.053 it switches. The
     switch persists at step 2e-5.
   - The physical branch is fine on both sides: the TRUE top eigenvalue, taken from the transfer matrix, admits a
     polynomial Q at every lam in [-0.3, 0] (residual <= 4e-14), and that Q gives mu exactly.
   - On the branch Newton reaches:
     - Q(i pi/2) = 0 to 1e-29;
     - (F) holds through u^{2L+1};
     - (P) fails (|Lam(i pi/2) - A(i pi/2)| = 6.6);
     - Lam is not an eigenvalue of t(u), and -r sinh^2(eta) q_1 is not in the spectrum of the generator.
   - Started at lam = -0.3 on the true solution and continued back, Newton jumps at the same lam* and arrives at
     lam = 0 at Q = 1 + 0.227 w - 0.746 w^2 ≠ 1, which also has Q(i pi/2) = 0.
   - So the two branches cross transversally on the real axis.
   - Same mechanism in the L = 3 failures: |Q(i pi/2)| ≈ 1e-29 on the wrong branch, and (P) is violated by 4.2 and 8.0.
8. **Fusion and the E2 identities (fusion_exact.py, exact rationals, q = 1/4, lam = log(3/2), two rate sets).**
   - Verified for L = 1, 2:
     - crossing t(-u-eta) = t(u), as a Laurent matrix identity;
     - t(u)t(-u) - A(u)A(-u) = O(u^{2L+2});
     - in the inhomogeneous chain (e^{theta_j} = 3, 5/2): t_theta(0) and t_theta(i pi/2) are scalar, with
       t_theta(0)^2 = A_theta(0)^2 and t_theta(i pi/2) = A_theta(i pi/2);
     - fusion t_theta(theta_j) t_theta(theta_j - eta) = A_theta(theta_j) A_theta(-theta_j) Id, where
       A_theta(u) = [A(u)/sinh^{2L}(u+eta)] ∏_j sinh(u-theta_j+eta) sinh(u+theta_j+eta).
   - This confirms the boundary factor and its L-independence at L = 1, 2.
   - The general-L fusion and quantum-determinant identities remain cited, as in §11.
9. **mu_L near lam = 0 (monodromy.py).**
   - Parameters: q = 1/2, rates (1, 1/2, 1/3, 1).
   - On circles |lam| = 0.1 .. 0.5: trivial monodromy, and the top eigenvalue stays >= 0.28 away from the others.
   - On a 2-D grid over |lam| <= 0.3: the continued top eigenvalue stays >= 0.29 (L = 5) and >= 0.44 (L = 4) away from
     the rest.
   - So mu_L is analytic for |lam| < 0.5. If J_q holds, its Taylor series is the formal T-Q series, so the T-Q series
     also has radius >= 0.5.

## Lemma J_q

**Set-up.**
- I reproduced the reduction in E5. The dimension count of §11 carries over verbatim: rank(F,P) = L+2 on
  span{w^0..w^{2L+2}}, and ker J_full = W := {T(dQ) + eps S}, so ker J = U ∩ W.
- Let M_L be the (L+1)×(L+1) matrix with:
  - rows: coefficients of w^{L+2}..w^{2L+2};
  - columns: T(w^1), ..., T(w^L), S, with eps free.
- Its top row is (0, ..., 0, c_L, 4). With X(0) = -c_L/4, this gives det M_L = ±4 det H.
- **det M_L ≠ 0 implies both** that the order-by-order T-Q system is uniquely solvable and that J is invertible. That
  is all the proof needs.
- §14 says "J invertible iff H nonsingular". The "only if" direction is not justified (if dim W < L+1, J can be
  invertible with H singular). It is also not needed.
- The obstruction relative to XXX is the "two top degrees" structure: T(w^k) has a nonzero coefficient c_k at degree
  L+2+k and c'_k at degree L+1+k. So M_L is upper Hessenberg instead of triangular.

**(a) Exact closed form for L <= 4: PROVED.**
- Method: jq_fast.py, symbolic in alpha, gamma, delta, beta and r = sqrt q, exact polynomial arithmetic in z = e^u.
- Result:

      det M_L · (d_L d_R)^L = (-1)^L (1-q)^{2L} [L]_q! P_L(alpha, gamma, delta, beta; r) / (4^{L-1} r^{L^2}),

  where [L]_q! = ∏_{k=1}^{L}(1 + q + ... + q^{k-1}).

| L | P_L (degree in rates / with r) | terms | coefficients |
|---|---|---|---|
| 1 | alpha+beta+gamma+delta (1 / 1) | 4 | all positive |
| 2 | (3 / 4) | 28 | all positive |
| 3 | (5 / 9) | 165 | all positive |
| 4 | (7 / 16) | 719 | all positive |

- Further facts:
  - P_L(q = 1) = ∏_{k=0}^{L-1}(c_L + c_R + k c_L c_R) exactly (L <= 4). These are precisely the factors of the XXX
    determinant of REVIEW_D (x + y + k).
  - P_L(q = 0) and P_L on each face with two rates set to zero are nonzero, with positive coefficients.
- Consequence: det H ≠ 0 for L <= 4, every r > 0 with r ≠ 1, and all nonnegative rates not all zero.
  - The poles at d_L = 0 and d_R = 0 are the K-normalisation (eps = a/d), not zeros.
  - The vanishing as q -> 1 is the XXZ -> XXX scaling, of order (1-q)^{2L}. After rescaling the limit is
    (-1)^L 4^{1-L} L! ∏(c_L + c_R + k c_L c_R) ≠ 0. It has the same rate factors as the XXX Lemma J of §11.
- Evidence for L = 5, 6 at fixed q: P_5 at r = 1/10, 1/2, 9/10 (335 terms) and P_6 at r = 1/2 (609 terms) also have
  all coefficients positive (jq_fast2.out).
- **Conjecture:** P_L ∈ Z_{>=0}[alpha, beta, gamma, delta, r] for all L. This would prove J_q in general. A
  combinatorial interpretation (a q-deformation of ∏(c_L + c_R + k c_L c_R)) is the natural route.

**(b) Two faces, every L: PROVED.**
- From item 5: c_k = 4^{L+2}(q^k-1)(a_0 - b_0 q^{-k}), with a_0 ∝ alpha·beta and b_0 ∝ gamma·delta. So all c_k
  vanish on the no-injection face alpha = delta = 0 and on the no-extraction face beta = gamma = 0.
- There M_L is upper triangular with diagonal (c'_1, ..., c'_L, 4), where

      c'_k = 4^{L+1}(q^k - 1)(a_1 - b_1 q^{-k}),

  and a_1, b_1 are the next Laurent coefficients.
- On these faces A factorises into two factors linear in z^2. This gives:
  - alpha = delta = 0: a_1/b_1 = q^{-L} (gamma + 1 - q) beta / (gamma (beta - 1 + q));
  - beta = gamma = 0: a_1/b_1 = q^{-L} (delta + 1 - q) alpha / (delta (alpha - 1 + q)).
- For positive rates and 0 < q < 1, take the first face. If beta > 1-q, the ratio exceeds q^{-L} >= q^{-k}. If
  beta < 1-q, it is negative. If beta = 1-q, then b_1 = 0 and a_1 ≠ 0. The second face is the same with
  (gamma, beta) -> (delta, alpha). So c'_k ≠ 0 for all k = 1..L.
- Hence det M_L = 4 ∏ c'_k ≠ 0 on both faces, for every L.
- Checked exactly for L = 1..6 on the first face and L = 1..5 on the second, three parameter sets each: upper
  triangular, and diagonal ∝ the formula (jq_triangular*.out).
- Consequences:
  - det M_L is a nonzero rational function for every L.
  - By continuity, **Lemma J_q holds for all L in an open neighbourhood of the two faces** (weak injection or weak
    extraction).

**(c) What this gives without the full lemma: a rationality bypass.**
- At any parameter point off the proper algebraic set Z_L = {det M_L = 0}, the proof of Theorem E goes through.
- Both sides of each cumulant identity are rational functions of (r, alpha, gamma, delta, beta):
  - kappa_n from perturbation theory of the simple eigenvalue 0;
  - the T-Q side from Cramer's rule with denominators det H^n.
- They agree on the dense set of physical parameters outside Z_L, so they agree identically.
- Hence **all cumulants kappa_n(L, q, rates) are given by the T-Q construction, for every L and every physical
  parameter**, read as the continuous extension at the (possibly empty) set Z_L ∩ {physical}. This uses only (b) and
  the cited E2 identities.
- What is not covered for L >= 5 is the statement "unique formal T-Q solution" at points of Z_L. (a) and the
  numerics suggest there are none.

**Does simplicity of the eigenvalue plus analyticity bypass J_q? No.**
- Simplicity of 0 gives analyticity of the true eigenvalue and its isolation in the spectrum of t(u). It says nothing
  about the T-Q side.
- The link between the true eigenvalue and the T-Q system is (F, P). (F) and (P) are satisfied by every eigenvalue,
  but not only by eigenvalues.
- Item 7 exhibits explicit non-eigenvalue T-Q solutions that satisfy (F).
- So local uniqueness of the (F, P)-solution through Lam_0 must come from somewhere, and that is J. Moreover, existence
  of the formal T-Q solution itself needs det H ≠ 0.
- Without J one would need a completeness statement (every eigenvalue admits a polynomial Q), which §11 deliberately
  avoids.
- The only genuine bypass I found is the rationality argument (c). It needs det M_L ≢ 0, which (b) supplies for all L.

**Counterexample search.**
- Physical region: none. Every exact evaluation (L <= 6) and every symbolic case (L <= 4) is nonzero. This includes:
  - the c_k = 0 surfaces rho = q^k;
  - the two-rate-zero faces;
  - q -> 0;
  - q -> 1 after rescaling.
- Complex and boundary parameters: det M_L does vanish, but only where expected:
  - at complex rates, e.g. alpha + beta + gamma + delta = 0 for L = 1;
  - at q = 1, to order (1-q)^{2L} (the degeneration of the parametrisation);
  - it has poles at d_L d_R = 0.
- Because P_L has positive coefficients, there is no zero at real r > 0 with nonnegative rates (L <= 4).

## Required fixes

1. **E6, third bullet; E5b; §13 "singularity at 0.1 < |lam| < 0.25"; status line "possible singularities".**
   - Problem: the plain T-Q system does not select the physical branch at finite lam. Spurious real branches with
     Q(i pi/2) = 0 cross it on the real axis (item 7). There is no singularity of mu_L at |lam| < 0.5 for the quoted
     parameters (item 9).
   - Fix:
     - define the finite-lam branch as the solution of (TQ) together with (P) (or monitor Q(i pi/2) ≠ 0);
     - state that the T-Q system alone has crossings;
     - delete the claimed singularity, or re-examine it with (P) imposed.
   - The blind-test values are unaffected: they are Taylor coefficients, and the formal series is unique.
2. **E5, "(P) for formal solutions".**
   - Add the hypothesis Q(i pi/2) ≠ 0 (T-Q at u = i pi/2 gives Lam(i pi/2) Q(i pi/2) = A(i pi/2) Q(i pi/2)).
   - It holds automatically for formal series through Q = 1. It is exactly what fails on the spurious branches.
3. **Lemma J_q statement.**
   - State it as det H ≠ 0 (equivalently det M_L ≠ 0, with eps free).
   - Replace "J invertible iff H nonsingular" by "det H ≠ 0 implies unique order-by-order solvability and invertibility
     of J".
   - Insert (a): proved for L <= 4, with the closed form above.
   - Insert (b): proved for all L near the faces alpha = delta = 0 and beta = gamma = 0, and det ≢ 0.
   - Insert (c): all cumulants proved for all L.
   - Leave as conjecture: positivity of P_L.
4. **E5, leading coefficients.**
   - c_k = 4^{L+2}(q^k - 1)(a_0 - b_0 q^{-k}) and rho = b_0/a_0 = (gamma delta/(alpha beta)) q^{L-1} follow
     analytically from A_top and A'_top in E4.
   - Replace "identified numerically" by this derivation.
5. **E1 wording.**
   - The transpose in K^+ is a relabelling m12 <-> m21; both K(-u-eta) and K(-u-eta)^T solve the dual equation.
     "Forced" applies to the matching with the generator, not to the dual equation.
   - The Hamiltonian constant c_0 can be upgraded to "exact symbolic identity, L <= 3".
6. **E3 and E2 statuses.**
   - E3 is now exact for L <= 8 and agrees with the all-L argument.
   - E2: fusion, scalars and crossing are exact for L = 1, 2. General-L fusion and the quantum determinant remain
     cited, as in Theorem D.
7. **Status paragraph.**
   - Suggested: "PROVED for L <= 4 given E2. For all L, all cumulants PROVED given E2 (rationality argument + J_q on
     the no-injection face). Uniqueness of the formal T-Q solution at every physical point for L >= 5 rests on the
     positivity conjecture for P_L (verified L = 5, 6 at sample q)."
