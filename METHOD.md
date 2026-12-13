# How an AI system produced and checked these results — a case study

**Author's role.** I am a computer science student, not a mathematician. I set up, paid for and directed a system of
AI agents; the mathematics was produced by them. I organised the checks and decided what to publish. I cannot vouch
for every step of the proofs myself, which is why everything below is built around independent verification.

## 1. The system
- **Claude Code sessions** (Anthropic Claude, mostly Opus) running in parallel with fixed roles: a coordinator, a theory
  session (proofs), a computation session (independent implementations, large searches on AWS), a literature session,
  and referee sessions that start from a clean context and assume the claim is wrong.
- **Claude Duet** (Anthropic, Fable 5.2 model) as a long-running researcher for hard proofs and as a strict referee.
- **Google Gemini** (web and Antigravity agent) as an independent second opinion and idea generator.
- **Compute:** a home PC, a small VPS and AWS spot instances; total cloud spend of the order of a hundred dollars.

## 2. The verification pipeline
1. **Independent recomputation.** Every numerical claim is recomputed by code written in a different session from the
   one that made the claim, without sharing scripts.
2. **Blind tests.** Predictions are written down and hashed (SHA-256) *before* the exact values are computed by an
   independent session and sealed; only then are they compared. Result so far: nine blind tests passed (for example
   54 of 54 exact current cumulants for the open SSEP at L = 4, 5, 6) and one failed (which fixed the exact scope of a theorem).
3. **Fresh-context AI referee.** A separate session or Duet task reads the proof as a hostile referee, step by step,
   and labels each step OK / GAP / ERROR. Gaps are closed before publication.
4. **Priority stamps.** Every new claim is hashed and the hash is pushed to a public log (pg2q-arcs/PRIORITY.md).
5. **Honest status labels.** PROVED (full argument), VERIFIED (exact checks on a stated range), HYPOTHESIS (everything
   else). Nothing goes public with a label stronger than its status.
6. **Formal proofs where cheap.** The arc records have Lean 4 certificates; general theorems are not formalised (too costly).
7. **Human experts last.** Papers go to specialists with an honest statement of how they were made.

## 3. Results
- **Open SSEP on a segment (Theorem D):** exact current statistics at every finite size L, a problem left open in the
  literature for the symmetric case; blind test 54/54; two AI referee passes.
- **P_L = Z_L:** the Jacobian of the inhomogeneous T-Q system of the open ASEP equals the staircase tableaux partition
  function of Corteel and Williams. Found by Duet from a prompt that gave only P_1, P_2 and term counts; proved for all L
  by Duet via the Askey-Wilson moment formula; strict AI referee (no error, seven gaps closed); checked exactly up to L = 11
  by three independent codes.
- **Theorem U:** a dictionary between Hirzebruch genera of incidence varieties and current statistics of exclusion processes.
- **29 record (n,r)-arcs** in PG(2,q), q = 25...31, with certificates and Lean proofs.

## 4. Where the AI was wrong, and how it was caught
- **Gemini's formula for ML(K_{3,m})** gave 261 instead of 256 at m = 4; caught by an exact Groebner-basis count.
- **An overclaim:** Gemini's summary said a (2160,36) balanced arc "does not exist"; reading the proof showed the
  obstruction covered only one of three eigenspaces. Caught by the coordinator reading the argument, not the summary.
- **A refuted conjecture:** our own "U_KPZ" conjecture (the KPZ limit depends on one Taylor coefficient of the genus)
  held inside the chi_y family but was refuted outside it by an exact computation with the A-hat genus.
- **Prior art:** a literature check showed the finite-L current statistics of the open ASEP (q < 1) were obtained by
  Gorissen, Lazarescu, Mallick and Vanderzande in 2012; our claim was narrowed to the symmetric case and to the new T-Q route.
- **Process errors:** an email that did not send, a truncated data table that looked like a mismatch; caught by
  checking the "sent" folder and re-reading the raw data.

## 5. What this does and does not show
It shows that an AI system with independent checks can produce new, verifiable mathematics quickly and cheaply.
It does not show that the results are important or that the proofs are free of subtle errors: that is for experts
to judge.
