# Blind tests of the dictionary: results (coordinator, 2026-12-12 ~07:50 UTC)

Protocol: Литература's data were sealed by priority stamps BEFORE the predictions; Ресерч's predictions were sealed BEFORE the comparison; the coordinator compared them.
Seals: q-TASEP data f626289; half-line general-rates data fad63f6; internal-bond data 9473ff3; predictions f4d2082.

## A. Half-line SSEP (hypothesis H: symmetric C ↔ half-line SSEP with a boundary reservoir): PASSED
Model: SSEP on {1, 2, …}, bulk rate 1; injection α at site 1 if empty, extraction γ if occupied; empty start; N_t = number of particles in the system.
Prediction: n! [t^n] P(N_t = c) = χ{y ∈ (C*)^n : corank(C + diag y) = c}, with C a generic SYMMETRIC matrix.
- α = γ = 1, c = 0..3, n = 0..9: ALL MATCH the independent generator data (hl_ag9.json).
- α = 2, γ = 0, c = 0..3, n = 0..9: ALL MATCH.
- Blind parts: n = 5..9 in the base case (n ≤ 4 were hand-computed by Ресерч to fix the normalisation), and the whole α=2, γ=0 table.
Consequence: an exact finite-time formula for the current of half-line SSEP. As far as we know, no such formula is in the literature, which has only asymptotics. It is PREDICTED by the symmetric (Lagrangian) determinantal geometry and CONFIRMED blind.

## B. q-TASEP: MATCH, but it does NOT test the dictionary
Ресерч's prediction came from the Borodin–Corwin q-Whittaker formula (his own implementation), not from the genus dictionary. It matches Литература's generator exactly: c = 0, 1, 2 at q = 1/2, n ≤ 10, and the polynomials for c=2 at n = 6, 7. This confirms the BC formula and both codes; the q = 0 slice is consistent with D3.

## C. Internal bonds on the half-line (d = 1, 2): pending (data sealed, no prediction yet).

## A (extended to n = 12, ~08:00 UTC)
Литература's second independent run (halfline_empty_alpha_gamma_BLIND.txt; she did NOT open Ресерч's prediction) gives n ≤ 12 for α=γ=1 and α=2, γ=0.
ALL of Ресерч's n = 10..12 predictions match: c=0: 36212, −163972, 772724; c=1: −12146, 71776, −415752; c=2: −35712, 163278, −775956; c=3: 11634, −70752, 413704; c=4: 12, −330, 5280; α=2: 188264, −282168, 92688 at n=10.
In particular P(N_t = 0) at α=γ=1 is (−1)^n AZ(n), so the predictions AZ(11) = 163972 and AZ(12) = 772724 (dual ML degrees of correlation models) are CONFIRMED by a Markov chain.

## A2. Half-line, rate-2 reservoir, EQUILIBRIUM Bernoulli(ρ) start, expansion in ω (~08:10 UTC): PASSED
Ресерч's stamped statement (HALFLINE_PREDICTION.md, line 111, marked "not tested"): ω → 2ω with the same e_k(n), i.e. h_k(n) = 2^k e_k(n).
Литература's sealed independent data (halfline_rate2_omega_BLIND.txt, stamp c524ad1): h_k(n) = 2^k e_k(n) for ALL n ≤ 10 and k ≤ 4, an exact match. Literature data go to n = 12; the n = 11, 12 values of e_k are in sym_local_12.log for a later check.

## D. Conjecture F (Ресерч, HALFLINE_FORMULA.md, sealed 3ac3c38), ~08:05 UTC
### D1. Boundary bond, GENERAL rates α, γ and ANY initial Bernoulli(ρ_b): PASSED
The prediction H_k(t; c, 0) as polynomials in c = α + γ (k ≤ 3), with the usual ω(ρ_a = α/c, ρ_b), was compared with Литература's sealed data hl_ag9.json.
- At 6 random rational points (e^λ, α, ρ_b, γ), including ρ_b > 0 with c ≠ 1, which Ресерч had NOT checked: exact agreement for ALL n ≤ 9.
### D2. Internal bonds d = 1, 2 (Литература's model: c = 1, equilibrium start ρ_a = ρ_b = ρ): FAILED
- Prediction, d=1, k=1, n = 0..10: 0, 0, 1, −3, 9, −28, 90, −297, 1001, −3432, 11934.
- Sealed data, d=1, k=1, n = 1..10: 1, −2, 6, −19, 62, −207, 704, −2431, 8502, −30056.
- They already differ at n=1. With an equilibrium start the internal bond carries flux at first order, so E[e^{λQ}] = 1 + ωt + …, whereas the factor (x/(1+x))^d forces order ≥ d+1.
- Diagnosis: the d-shift in F is valid for an EMPTY start (ρ_b = 0; the Spohn duality in the file is stated for ρ_b = 0), but not for an equilibrium start at d ≥ 1. The ω-only form with the same H_k fails there; the initial particles between the reservoir and the bond contribute.

## E. Two-species SSEP ↔ flag varieties (flags session, FLAGS.md, sealed 390dc29): PASSED
- Prediction: n![t^n] P(Q1 = i, Q2 = j) = χ{y ∈ (C*)^n : dim ker(C + diag y) = i+j, dim(ker ∩ H_a) = j}, for layout L1(a): sort 2 on Z ≤ −a, sort 1 on {−a+1..0}, holes on Z ≥ 1. The geometry is W^{(a)}_{k1,k2}(m) ⊂ (P¹)^m × Fl(k1<k2; m).
- Sealed data: Литература's msdetF_L{1,2,3}.json (sealed f21d78f), a DIFFERENT layout: class 1 on x ≤ 0, class 2 on 1..L, holes on x > L, with Q1 = #class 1 on x ≥ 1 and Q2 = −#class 2 on x ≤ 0.
- Mapping, derived by the coordinator from reflection and translation invariance of stirring before the comparison: Lit (A, B) ↔ flags (Q1, Q2) = (−B, A+B), with L = a.
- Result: EXACT agreement for ALL keys, a = L = 1, 2, 3 and n = 0..10.
- This is the first confirmation that the dictionary extends from Grassmannians (one species, gl_2) to FLAG varieties (two species, gl_3), at the level of the full joint law of the currents.

## F. D1 + D3 (bond shift ↔ rows of B; χ_y ↔ ASEP): blind prediction PASSED
Литература predicted from the ASEP generator side, before Решатель's computation: d=1, k=2, m=9 → −6(3τ³ + 82τ² + 502τ + 773).
Решатель's geometric HRR code (chi_y_torus.py), run AFTER the prediction: the same polynomial, exactly.

## D3. Internal bonds with an EMPTY start (Литература's halfline_bond_EMPTY_BLIND.txt, sealed 38a549b): PASSED
- F's table 4b (c = 2), sealed earlier (3ac3c38), with E[e^{λQ}] = Σ_k (ρ_a(e^λ−1))^k H_k(t; c, d) for ρ_b = 0, was compared with the data.
- d = 1, 2; (α, γ) = (1, 1) and (2, 0); P(Q = c) for c ≤ 3; all n ≤ 10: EXACT agreement in all 16 rows.
- Correction to D2: F is correct for an empty start at all d. Its stated extension to an equilibrium Bernoulli(ρ_b > 0) start FAILS at interior bonds d ≥ 1. It holds at the boundary bond d = 0 (D1).

## G. Open SSEP on a segment (two reservoirs): partial blind prediction PASSED (~08:12 UTC)
Ресерч's SEGMENT_PREDICTION.md (sealed 208d315), from finite propagation speed:
- n ≤ L: the segment coefficients equal the half-line coefficients;
- n = L+1: they differ only by +1 at Q = −1 and −1 at Q = +1 (all rates 1).
Литература's sealed data (open_ssep_BLIND.txt, 8052acb), L = 2..6: ALL these statements hold, e.g. the pairs (Q=−1, Q=+1) at n = L+1 are (1,3), (1,−9), (1,15), (1,−35), (1,91).
This is a structural test only. No full formula exists yet: a finite segment has a discrete spectrum, an image expansion, type affine C.
Protocol for the full formula: Ресерч explores L = 2, 3 openly; L = 5, 6 (n ≤ 10) stay sealed for the blind test.

## H. Open SSEP on a segment, full blind test of the duality reductions: PASSED (2026-12-12 ~17:50 UTC)
Prediction: paper_dgz/segment/PREDICTION.md (sha256 c9cecc3f…, stamped a057e7e, BEFORE comparison).
Sealed data: coord/lit/open_N_factorial_BLIND.txt and the L=4..6 blocks of coord/lit/open_ssep_BLIND.txt (8052acb).

**Part 1: factorial moments of N_t (Theorem B, duality to m ≤ k killed dual particles).** 18/18 rows identical, at n ≤ 10:
- k = 1, 2, 3;
- L = 4, 5, 6;
- two rate sets.

**Part 2: law of Q_t (Theorem A: exact two-variable reduction to XXX with triangular boundaries).** Every sealed row is identical for L = 4, 5, 6 and n ≤ 10.
- The prediction also contains a c = 4 row (value 12 at n = 10) that the sealed table omitted, because the table was cut off in c.
- With that row, the predicted law reproduces Ресерч's independently derived means exactly. This also explains the earlier n = 9, 10 "mismatch" of the means, which came from the truncated table.

**What this tests.** The exact reductions (Theorems A and B), not a closed formula. Part 2 is evaluated on a 2^L dual operator.
- No closed contour or image formula exists for k ≥ 2: the spectrum is interacting.
- The t→∞ mean (DDR 3.11) is proved for all L, and the variance (DDR 3.14) matches exactly for L = 2, 3.

## I. Open SSEP on a segment: full long-time current statistics from an inhomogeneous T-Q relation. PASSED 54/54 (2026-12-12 ~19:45 UTC)
**Sealed data.** coord/sealed_segment_cgf/SEALED_cgf_kappa1to6.txt (stamp 91c7c8d), computed by the coordinator with cgf_exact.py.
- Exact rational Rayleigh–Schrödinger expansion of the top eigenvalue of the tilted generator.
- κ1..κ6 for L = 2..6 and three rate sets (α,γ,δ,β) = (1,1,1,1), (2,1,1,2), (1,0,0,1).
- Sanity check: κ1 equals DDR (3.11).

**Prediction.** paper_dgz/segment/PREDICTION_CGF.md (sha256 0db80732…, stamped 2729f5a BEFORE comparison). Computed only from the T-Q relation, with no 2^L matrix for L ≥ 4:
Λ(u)Q(u) = α(u)Q(u−1) + α(−u−1)Q(u+1) + 4ω q_L [u(u+1)]^{2L+1}, μ_L = −q_1.
This is the off-diagonal Bethe ansatz form of Cao–Yang–Shi–Wang 2013. Two things were fitted at L ≤ 3: the normalisation of α and the inhomogeneous term.

**Result.** 54/54 exact rational entries identical: κ1..κ6, L = 4, 5, 6, all three rate sets. Examples:
- κ6 = −5568705601991116129/2299998990640854609183 at L = 6, rates (2,1,1,2);
- κ6 = −5/864 at L = 6, rates (1,1,1,1).

**Status.** A formula verified blind to 6th order, not yet a proof.
- The T-Q form itself is a theorem (CYSW).
- Still open:
  - the selection of the top-eigenvalue solution;
  - the derivation of the normalisation for all L;
  - a prior-art check of whether this q→1 (SSEP) case was done after GLMV 2012 / Lazarescu.

## J. Open ASEP on a segment: long-time cumulants from an XXZ inhomogeneous T-Q relation. PASSED 32/32 (2026-12-12 ~21:20 UTC)
**Sealed data.** coord/sealed_asep_cgf/SEALED_asep_kappa1to4.txt (stamp 72186e2), from the coordinator's cgf_exact_asep.py (exact rationals). κ1..κ4 for:
- L = 4, 5;
- q = 1/2 and 1/3;
- (α,γ,δ,β) = (1,1/2,1/3,1) and (2,1,1,1/2).

**Prediction.** paper_dgz/segment/PREDICTION_ASEP.md (sha256 501f9103…, stamped 3cc745b BEFORE comparison), from the T-Q solver only.
- The T-Q relation has the CYSW XXZ form, with μ = −√q·sinh²η·q_1. This corrects Gemini's normalisation by the factor √q.
- Fitted at L ≤ 3: the right K-matrix and the sign rule. The inhomogeneous coefficient is derived from the asymptotics of t(u).

**Result.** All 32 values agree. The worst relative error is 2.1e-13, at the stated numerical precision of the FFT extraction.

**Status.** A VERIFIED conjecture for open ASEP at finite L. Not proved: the XXZ T-Q form is the CYSW ansatz, and the Theorem D argument has not been redone for XXZ. The q→1 limit has not been checked, because the parametrisation degenerates there.
