# P_L = Z_L (paper doi:10.5281/zenodo.25148528)
- code/jq_fast.py, common.py: exact det M_L, symbolic in the rates (L <= 4) or at fixed r (L = 5, 6); outputs *.out, *.pkl.
- code/verify_staircase.py: independent enumeration of staircase tableaux from the Corteel-Williams definition, compared with
  the stored det M_L; verify_L56.log. Written in a separate session before the all-L proof existed.
- data/RESULT_LOG.md: dated log of the claims as they arrived (with what was and was not checked); hashes in PRIORITY.md.
- referee/REVIEW_E.md: the earlier AI referee report that proved the case L <= 4 and conjectured positivity.
- prompts/duet_task1.md: the exact prompt given to Claude (Duet) that produced the staircase-tableaux identification.
The all-L proof, its strict AI referee pass and the companion script check_theorem.py were produced inside Claude Duet;
the proof text is the paper itself.
