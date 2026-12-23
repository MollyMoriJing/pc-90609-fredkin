# Work log: PC-90609 (periodic colored Fredkin chain)

Times are local machine time on 2026-12-22 (the machine reports EST). The full agent session (Claude Code,
Claude Opus 5.5) is in `trace/`.

* 14:42–14:50 Read the Physics Commons rules, downloaded the public problem list and the list of all issues, and
  looked for problems with no submissions that a laptop can settle exactly.
* 15:01 Chose PC-90609 (accepted 2026-12-22 15:43 UTC, no solution issue yet). Read the statement in the proposal
  issue #4601, including the table of exact counts for s = 2, 3.
* 15:02 `brute.py`: union–find over all (2s)^N words with the two moves and the mark rule exactly as stated.
  Reproduced every entry of the proposal's table (s=2, N=3..7; s=3, N=3..5), and the uncolored values N+1, N+2.
* 15:03 `analyze.py`, `analyze2.py`: grouped mark-free components by the cyclically reduced word (cancel u_a d_a).
  Observations: the reduced word is constant on components; mark-free components have an all-up or all-down
  reduced word; for N odd each necklace gives one component; for N even a necklace of primitive period p gives
  gcd(p,2) components; the balanced sector (no survivors) gives 2 components.
* 15:04 `formula.py`: conjectured D_s(N) from these observations; it matched all available counts, including s=2,
  N=8, 9 and s=3, N=6.
* 15:05 `label.py`: full label (frozen word / necklace / anchored word up to even rotations / crossing parity) and a
  check that it separates exactly the components, marked ones included. Passed for s=1, N≤12; s=2, N≤10;
  s=3, N≤7.
* 15:07 `formula_all.py`: closed form for the total number of components via the transfer matrix
  T (no u_a followed by d_a) and Burnside's lemma; eigenvalues s ± sqrt(s^2 - s) from the characteristic
  polynomial x^(2s-2)(x^2 - 2sx + s) (checked with sympy for s ≤ 4, proved in proof.md).
* 15:08 `brute.c`: C transliteration of `brute.py` for speed; larger cases (s=2, N≤13; s=3, N≤9; s=4, N≤8; s=5, N≤7;
  s=6, N=6) all agree with both formulas.
* 15:08 Opened the sources: Srinivasan–Kundu–Balram arXiv:2612.18751v1 (Sec. IV states the open question),
  Pronko arXiv:2507.18291v2 (uncolored counts N+1, N+2 and the two balanced classes).
* 15:11 Wrote `proof.md`: confluence of cyclic cancellation, invariants (reduced word, survivor parity, crossing
  parity), normal forms (block words) and the two relations B(c,t)~B(c,t-2), B(c,t)~B(rot c,t+1), the
  classification theorem, the mark criterion, and both counting formulas.
* 15:12 `code/run_all.sh` reruns everything; output in `check_output.txt` (all checks pass).
* An independent reviewer (fresh agent given only the problem statement, proof and code) re-derived and re-tested
  the result; see the notes at the end of this log.

## Later on 2026-12-22 (times local, EST)

* 15:17 Launched an independent reviewer agent with only the problem statement, `proof.md` and `code/`.
* 15:28 This session stopped at the account's usage limit; the reviewer stopped at the same limit after finishing
  its computations. Nothing was posted.
* 19:04 Resumed. Found that an independent solution of PC-90609, issue #5222, had been posted at 15:58 EST
  (20:58 UTC). Its work log records its start at 20:38 UTC, after this proof was finished (20:11 UTC). The two
  results agree.
* 19:06 The reviewer finished its report: no error that makes a result false; eight small proof gaps and several
  overstatements about what the code checks.
* 19:08–19:10 Fixed all of them (see `review/README.md`): proof.md gaps closed, `label.py` now asserts
  Proposition 7 and the stack method, `formula_all.py` checks both forms of Theorem 8 and compares with counts
  produced in the same run. `run_all.sh` rerun; all checks pass (`check_output.txt`).
