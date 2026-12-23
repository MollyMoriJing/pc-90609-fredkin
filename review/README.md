# Independent re-check of the PC-90609 solution

A separate Claude Code agent (Claude Opus 5.5) was given only the problem statement, `proof.md` and `code/`, and was
asked to find errors, not to agree. It wrote its own programs from the problem statement and did not import
anything from `code/`.

## What it ran

* `rb.c`: its own union–find over all words, with a different encoding and with hops generated explicitly in both
  directions. Usage `./rb s N [1]`; with the third argument it also checks the Section 5 label (implemented from the
  text of `proof.md`) word by word. Outputs: `rb_label_out.txt`, `rb_mid_out.txt`, `rb_big_out.txt`.
* `rcheck.py`: a separate Python breadth-first search, the formulas of `proof.md`, random-order checks of Lemma 1,
  an exhaustive check of Lemma 3 and of every case in the proof of (I3), and checks of the hop sequences of
  Proposition 5. Output: `rcheck_output.txt`. Needs SymPy.
* `compare.py`: compares the C outputs with its own implementation of the formulas. Output: `compare_output.txt`.

## Results

* Component and mark-free counts agree with both formulas for 88 pairs (s, N): s=1, N=3..22; s=2, N=3..14;
  s=3, N=3..11 (about 3.6×10^8 words); s=4, N=3..9; s=5, N=3..8; s=6..8, N=3..7; s=9, 10, N=3..6; s=11, 12,
  N=3..5; s=13, 15, N=3, 4; s=20, N=3. No mismatch.
* The label is constant on every component, distinct across components, and predicts the mark status of every
  component, on 82 of these pairs. No violation.
* Lemma 1: 24,000 random cancellation orders give the same survivors and arcs; the stack method agrees.
* Lemma 3 and (I3): exhaustive over 347,424 (word, move) pairs; all six cases of the (I3) analysis occur and match.
* Proposition 5: the hop sequences of (iv) and (v) are valid and land on the stated block words in 70,040 cases;
  steps (i)–(iii) reduce 2,652 random words to block words by valid moves, with Λ dropping by 2 in step (i).
* Theorem 8: F_s(n) equals tr T^n for s ≤ 6, n ≤ 14, and equals the exact expansion of μ₊ⁿ + μ₋ⁿ for s ≤ 4, n ≤ 12.

## Findings and how they were addressed

The reviewer found no error that makes any result false. It listed eight small gaps and some overstatements; all
were fixed in `proof.md` and `code/`:

1. Isolation of peak-free words: both sides of every move contain a peak (Section 1).
2. Lemma 1: the case q = q′ ⇒ p = p′ is now stated.
3. Lemma 2(a): the arc of a site inside (p, q) cannot run the long way round; argument added.
4. Proposition 5(iii): explicit procedure and termination for collecting the peaks.
5. Proposition 7: the block word with the required rotation is obtained from Proposition 5.
6. Linear-time canonical form of a necklace (Booth's algorithm) now mentioned.
7. Proof of (I3): l = 0 holds along a path by (I1).
8. Remark after (I3): W changes by 0 or ±1 when l ≥ 1.

Presentation: "cyclic word" is no longer used for two things in Theorem 8; the eigenvalues are now μ±; the ranges
in Section 7 are stated exactly; `brute.c` is described as a transliteration of `brute.py`; `label.py` now asserts the
Proposition 7 prediction and tests the stack method; `formula_all.py` compares with counts produced in the same run
and evaluates Theorem 8 both through tr Tⁿ and through the closed form.
