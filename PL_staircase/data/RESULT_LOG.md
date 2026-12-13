# P_L (ASEP T-Q Jacobian, Lemma J_q) = staircase tableaux generating function? (Duet, 2026-12-13)

Hypothesis (Claude Duet, Opus 5.5, task 1): P_L(alpha,beta,gamma,delta; r) = Z_L(alpha,beta,gamma,delta; q=r^2, u=1),
the Corteel-Williams staircase tableaux partition function. c_L = alpha+gamma, c_R = beta+delta.
If true for all L, P_L has positive coefficients by construction, so Lemma J_q (det H != 0) holds for every L, closing
the last gap of Theorem E (open ASEP T-Q cumulants).

Checked by the coordinator (independent, own exact P_L from review_E/jq_fast_L*_sym.pkl):
- P_1, P_2, P_3 from Duet's predicted_P_L.txt equal ours at (a,b,g,d,r) = (2,3,1,5,2), (1,4,3,2,3), (3,1,2,1,5):
  P_3 = 120356, 402184, 1107837 (both). Term counts 4, 28, 165, 719 agree for L = 1..4.
- q = 1: Z_L = prod_{k<L}(c_L + c_R + k c_L c_R) with c_L = alpha+gamma, c_R = beta+delta matches P_2(r=1) (sympy factor).
- Our P_4 at the same points: 94048216, 1847176336, 42087901377 (sent to Duet for comparison).
Status: HYPOTHESIS (verified L <= 3 at 3 points, term counts L <= 4). Proof of P_L = Z_L for all L: asked of Duet (Fable 5.2).

Duet task 2 (referee of STIELTJES_AZ.md): PROVED with minor gaps; recomputed AZ(0..18), s(0..18), both Hankel lists k<=9: all match.
Gaps: AZ(n) not defined in the write-up; Prop 0 needs a precise non-explosion bound + citation for the forward equation;
Thm 1 step 5 uses Cor 2 before proving it (reorder); Cor 2 should justify v_i({i}) = (-1)^i and connectedness;
general alpha != gamma: S has a diagonal potential term (not a pure weighted Laplacian), still nonnegative. Adds determinacy via Carleman.

## Update 2026-12-13 ~03:35 UTC (Duet, Fable 5.2)
- det M_L (from our unchanged jq_fast.py) equals the staircase tableaux sum Z_L exactly: L = 1..5 with r symbolic (zero
  difference; P_5 has 2392 terms), L = 6 at 127 rational values of r (enough by the degree bound in r).
- Consequence (if confirmed): Lemma J_q holds for L <= 6 (was L <= 4); positivity by construction of Z_L.
- All L: reduced to one open identity for the residual R_L of the T-Q solution; the Hessenberg shape and a closed form
  for the subdiagonal are checked for L <= 7, not proved.
- Coordinator status: L <= 4 confirmed independently earlier (3 points); L = 5, 6 are Duet's computations, not yet re-run here.
- Gemini T7 (Antigravity) independently went to staircase tableaux and is verifying L = 4 (6144 tableaux vs 719 terms).

## Coordinator's independent check (own enumeration, coord/duet/verify_staircase.py), 2026-12-13
- Own staircase-tableaux enumerator written from the Corteel-Williams definition (not Duet's or Gemini's code).
- L = 1..4 (r symbolic P_L): Z_L/P_L = 1 exactly at 3 rate points x r in {3/7, 5/2}.
- L = 5 at r = 1/10, 1/2, 9/10 and L = 6 at r = 1/2 (P from fixed-r pkl files, where sympy stores the primitive integer
  form): Z_L/P_L is a constant independent of the rates at each r (10^-20, 2^-20, 10^-20; 2^-30), identical at all 3 rate
  points, i.e. equality up to the integer content that sympy's factor_list strips at rational r. VERIFIED (numerically
  exact at 3 rate points per r), consistent with Duet's exact L <= 6 result.

## Duet results 2026-12-13 ~03:40-03:52 UTC (claims; not yet checked by the coordinator)
- D1 kappa_2 of open ASEP = sum over PAIRS of staircase tableaux / Z_L^3: proved for gamma = delta = 0, any q; exact to L = 6.
  All four rates: pair form via polynomials Y_L (positive L <= 3), no tableau statistic found. kappa_3, kappa_4: data only.
  Correction: J = (alpha beta - q^{L-1} gamma delta) Z_{L-1}/Z_L.
- D2 AZ(n): exact to n = 121; Jacobi coefficients exact to index 59, no closed form. Fits: b_n ~ 2 sqrt(lambda_n) ~ (pi sqrt2/3) sqrt n
  (half-range Hermite, variance zeta(2)); AZ(n+1)/AZ(n) ~ pi sqrt(n/6) + ln2/2. Proved: AZ(n)^{1/n} ~ sqrt n, no spectral gap.
  P(N_t = 0) ~ 1.0318 exp(-zeta(3/2) sqrt t / (2 sqrt pi)) (7 digits). ASEP version: always Stieltjes (proved), atom at 0 for q>p,
  explicit gap for q<p.
- Novelty audit (short search): Jacobian = tableaux NEW; AZ Laplacian identity not in print (numbers = Amendola-Zwiernik table);
  SSEP finite-L CGF "partially known": open ASEP finite-L solved in the literature for every L, q -> 1 limit left open.
  ACTION: check which paper solves open ASEP finite L (likely Gorissen-Lazarescu-Mallick-Vanderzande PRL 2012) -> affects the
  novelty claim of Theorem E (our T-Q route/proof may be new, the formula may not).

## Novelty check of Theorem E vs GLMV (coordinator, 2026-12-13, arXiv:1207.6879v2 read in full by a fetch agent)
- GLMV PRL 109 170601 (2012): finite-L CGF of open ASEP (q<1, all rates) as a parametric representation via W_B and a
  nonlocal functional equation; derived by matrix ansatz; "some identities guessed by induction rather than proved",
  proof deferred to "Lazarescu et al., in preparation"; checked exactly L<=7, DMRG L<=100. NO T-Q relation; they write the
  Bethe equations "have not yet been derived". They state: "The diffusive limit q->1 represents an important open analytical problem".
- Consequences: Theorem D (SSEP, q=1) answers exactly the problem GLMV call open. Theorem E (ASEP) is NOT new as a formula
  for the CGF; new are (i) the inhomogeneous T-Q / Bethe-ansatz route GLMV say was not derived, (ii) a proof valid for
  L<=6 (Lemma J_q via staircase tableaux), (iii) Jacobian = staircase tableaux. TODO: check numerically that Theorem E's
  cumulants agree with GLMV's parametric formula (consistency), and read Lazarescu's thesis 1311.7370 for a T-Q/ABA link.

## Duet 2026-12-13 ~04:20 UTC (claims, unchecked)
- P_L thread: whole T-Q solution is a convolution of tableau moments: Q^(L)(W) = a^(L) sum_l beta_l phi_l(W) mu_{L-l},
  mu_j = Z_j/lambda_j, beta_l = (-4r/(1-q))^{l-1}/[l]_q, phi_l depend on r only (phi_1 = W, phi_2 = W^2). Exact to L = 6.
  Then residual R_L = c_R(L) mu_L, so proving this formula proves det M_L ∝ Z_L for all L. Next: closed form of phi_l and a
  proof via Askey-Wilson moment relations (Uchiyama-Sasamoto-Wadati link).
- Theorem U conjectures (document "Theorem U conjectures" in Duet): (1) half-line ASEP formula for any boundary rates matches
  the exact process to order 12, first moment proved, the Adams boundary weight FAILS for tau != 1; (2) corrected extension
  for interior bond, verified up to 3 variables; (5) two-sided ASEP needs a sum over left/right sectors, checked at 2 points;
  (3),(4) one proved first step each + untested hypothesis. Novelty vs He's half-space ASEP paper unchecked.

## Duet 2026-12-13 ~04:42 UTC: ALL-L PROOF CLAIMED (not refereed)
- T-Q solution Q from a q-difference equation in the moments of C = D + E (lattice q-analogue of Faulhaber odd-power sums):
  proves the convolution formula. Residual identity follows from the Moment Lemma to order L+1, hence P_L = Z_L.
- Moment Lemma: with G the Stieltjes transform of C, Lam(t) G(k0 h(1/t)) + Lam(1/t) G(k0 h(t)) is a polynomial of degree <= 2
  in W without constant term. Proof: Askey-Wilson Pearson equation; jumps of the two Cauchy transforms cancel -> Laurent
  polynomial; two zeros pin it to f2 W (W + Y/2). First for small AW parameters, then all rates by rational continuation.
- Cited (checked numerically, not re-derived): Uchiyama-Sasamoto-Wadati (DEHP moments = AW moments, checked n <= 7),
  Corteel-Williams (tableaux = DEHP, checked L <= 6). Checks: exact L <= 6, residual identity L = 7..9, 20-digit quadrature.
- Status: PROOF WRITTEN, steps 3-5 terse; strict referee requested (Duet, separate task).

## Duet GLMV comparison, 2026-12-13 ~04:55 UTC
- GLMV parametric formula, exact tilted generator, and a T-Q system rebuilt from our code give the SAME kappa_1..kappa_4 for
  L = 1..5 at q = 1/2, 1/3 (consistency of Theorem E confirmed). GLMV untested where |a|,|b| > 1.
- Prior art: Lazarescu thesis ch. V and Lazarescu-Pasquier 2014 have a HOMOGENEOUS T-Q with the counting field and claim the
  proof of GLMV. Also Wen et al. 2015 (abstract only). New (as far as found): cumulants from the INHOMOGENEOUS polynomial-Q route
  with the Z_L (staircase) Jacobian, q != 0.
- 2026-12-13 ~05:07 UTC: user budget decision: Duet paused all tasks except the strict referee of the all-L proof (Fable).

## 2026-12-13 ~05:46 UTC: STRICT REFEREE of the all-L proof (Duet, separate task): NO ERROR
- Holds after closing 7 gaps (closed in the refereed document): tail estimate for the outer branch, cancellation of poles at
  xi = +-1, boundedness at spectral edges, unstated genericity in Part 7; 'locally invertible map' step not needed.
- Cited, not re-proved: Corteel-Williams Thm 4.2 (verified exactly to order 9 at 5 points). Range of cited theorems:
  0<q<1, positive rates, |a|,|b|,|c|,|d|<1; the proof's working region meets it (then rational continuation).
- Rechecked P_L = Z_L exactly up to L = 11. Papers read through a fetch tool, not raw PDFs.
- Status: PROVED (one AI referee pass) + coordinator's own check L<=6. Needs: our own reading / second referee before Zenodo.

## Open KPZ (K1-K3), Duet 2026-12-13 ~05:50 UTC (relayed figures, not rerun)
- K1 VERIFIED: Barraquand-Le Doussal first four cumulants of open KPZ match exact ASEP (16..512 sites, extrapolated) to <1e-6.
  Variance for all u,v > -1: continuation beyond their line u+v=0 matches ASEP to 3e-7 at 6 points (derivation HYPOTHESIS).
- K2 VERIFIED (novelty HYPOTHESIS): every cumulant = half an L-derivative of a Yang-Yang action, E(s) = -s/24 + (1/2) d_L Phi(s,L).
- K3 VERIFIED (inside ASEP deformations only): the limit forgets the two extra boundary parameters.
