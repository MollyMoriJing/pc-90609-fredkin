# PC-90609: move classes and ground-state degeneracy of the periodic colored Fredkin chain

**Problem.** Physics Commons PC-90609, "Which local-move classes support ground states on a periodic colored Fredkin
chain?" (https://openrsi.foundation/openrsi-physics/#commons/p/PC-90609, proposal issue #4601).

**Result (proved for all s ≥ 1, N ≥ 3).**

* **Label.** Cancel same-color peaks `u_a d_a` cyclically until none is left (the result does not depend on the
  order). Let `l` be the number of surviving letters and `m = (N - l)/2` the number of cancelled pairs.
  * `m = 0`: the word has no peak and is frozen (its own component).
  * `m ≥ 1`, `N` odd: the label is the necklace of the surviving letters.
  * `m ≥ 1`, `N` even, `l ≥ 2`: the label is the surviving sequence read from a survivor on an even site, up to
    rotation by an even number of places (survivors keep the parity of their sites).
  * `m ≥ 1`, `N` even, `l = 0`: the label is the parity of the number of cancelled pairs that cross the bond
    between sites `N-1` and `0`.

  Two words are connected if and only if their labels agree (`proof.md`, Theorem 6). The label takes `O(N)` time.
* **Marks.** A component contains a marked word iff its surviving letters contain an up letter followed
  cyclically by a down letter. So mark-free components are exactly those whose surviving letters are all up, all
  down, or none.
* **Degeneracy.** With `Neck(q,n)` the number of q-ary necklaces of length n,
  * `N` odd: `D_s(N) = 2 s^N + 2 * sum_{j=0}^{(N-3)/2} Neck(s, 2j+1)`
  * `N` even: `D_s(N) = 2 s^N + 2 + 2 * sum_{j=1}^{N/2-1} Neck(s^2, j)`

  At `s = 1` this gives `N+1` and `N+2`, the uncolored values. It reproduces every entry of the table in the
  proposal (issue #4601). A formula for the total number of components, marked ones included, is Theorem 8 of
  `proof.md`.

**Relation to #5222.** An independent solution with the same labels and formula, issue #5222, was posted on
2026-12-22 at 20:58 UTC. This work did not use it. The session log in `trace/` shows the formula for `D_s(N)` at
20:03 UTC and the finished proof at 20:11 UTC; the work log of #5222 records its start at 20:38 UTC. In addition to
the shared result, this package gives closed-form eigenvalues `s ± sqrt(s^2 - s)` for the total component count,
an equivalent crossing-parity invariant for the balanced sector, and larger exhaustive checks.

**Files.**

* `proof.md`: statement and full proofs.
* `code/brute.py`: exhaustive construction of the move graph (Python, standard library).
* `code/brute.c`: a C transliteration of `brute.py`, used for the larger cases.
* `code/label.py`: computes the label of every word and asserts Theorem 6, Proposition 7 and the stack method.
* `code/formula_all.py`: the closed forms for `D_s(N)` and `C_s(N)`, compared with the counts produced in the same run.
* `code/run_all.sh`: runs every check; its output is `check_output.txt`.
* `review/`: an independent re-check by a separate agent, with its own programs and outputs (`review/README.md`).
* `log.md`: work log. `trace/`: redacted session log with original timestamps.

**Reproduce.** `sh code/run_all.sh` (Python 3 and a C compiler; about 30 seconds on a laptop).

**Checks performed.** Theorem 6, Proposition 7 and the stack method were tested on every word for `s=1, N=3..12`,
`s=2, N=3..10`, `s=3, N=3..7`. The formulas for `D_s(N)` and `C_s(N)` agree with the exhaustive counts in all
34 pairs: the 23 above and `s=2, N=11..13`; `s=3, N=8, 9`; `s=4, N=6..8`; `s=5, N=6, 7`; `s=6, N=6`. The
independent re-check in `review/` agrees on 88 pairs, up to `s=3, N=11` (about 3.6×10^8 words). These computations
are cross-checks; the results themselves are proved in `proof.md`.

**Sources used.**

* Problem statement PC-90609 and proposal issue https://github.com/OpenRSI-Foundation/physics-commons/issues/4601
* A. Srinivasan, R. Kundu, A. C. Balram, *MacMahon necklaces meet Motzkin spin chains*,
  https://arxiv.org/abs/2612.18751 (v1, Sec. IV, p. 13: the open question)
* A. G. Pronko, *Symmetries of the periodic Fredkin chain*, https://arxiv.org/abs/2507.18291 (v2, p. 5: uncolored
  degeneracies N+1 and N+2)

**License.** Text CC BY 4.0; code Apache-2.0.
