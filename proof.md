# PC-90609: complete classification of the move classes of the periodic colored Fredkin chain

**Result.** For every number of colors $s\ge 1$ and ring length $N\ge 3$ we give a label, computable from a word in
$O(N)$ time, that is constant on each connected component of the move graph and takes different values on
different components (frozen words and components containing marks included). A component is free of marks
exactly when its label is "all up" or "all down" (or the balanced label). Counting these labels gives, with
$\mathrm{Neck}(q,n)=\frac1n\sum_{d\mid n}\varphi(d)\,q^{n/d}$ the number of $q$-ary necklaces of length $n$,

$$
D_s(N)=
\begin{cases}
2s^N+2\displaystyle\sum_{j=0}^{(N-3)/2}\mathrm{Neck}(s,\,2j+1), & N \text{ odd},\\[3mm]
2s^N+2+2\displaystyle\sum_{j=1}^{N/2-1}\mathrm{Neck}(s^2,\,j), & N\text{ even}.
\end{cases}
$$

For $s=1$ this gives $N+1$ ($N$ odd) and $N+2$ ($N$ even), the uncolored counts. For $s=2$, $N=3,\dots,8$ it gives
$20,42,76,158,284,590$ and for $s=3$, $N=3,\dots,6$ it gives $60,182,514,1568$, the values in the table of the
proposal (issue #4601). We also give the total number of components $C_s(N)$ (Theorem 8). Both formulas were
compared with an exhaustive search of the move graph for 34 pairs $(s,N)$, up to $4^{13}\approx 6.7\times10^7$ words,
and by a separately written re-check for 88 pairs, up to $6^{11}\approx 3.6\times10^8$ words (Section 7).

Everything below is proved; the computer search is only a cross-check.

---

## 1. Setting and notation

Sites are $\mathbb Z_N=\{0,1,\dots,N-1\}$, $N\ge 3$. The alphabet is $\Sigma=\{u_1,\dots,u_s,d_1,\dots,d_s\}$; letters
$u_a$ are *up* letters and $d_a$ *down* letters of color $a$. A word is a map $w:\mathbb Z_N\to\Sigma$.

* A **peak** of $w$ at $i$ is a pair $(w_i,w_{i+1})=(u_a,d_a)$ (same color).
* **Hop** at $i$: $(w_i,w_{i+1},w_{i+2})=(u_a,d_a,x)\ \leftrightarrow\ (x,u_a,d_a)$, any letter $x$.
* **Recolor** at $i$: $(w_i,w_{i+1})=(u_a,d_a)\ \leftrightarrow\ (u_b,d_b)$.
* $w$ is **marked** if $(w_i,w_{i+1})=(u_a,d_b)$ with $a\ne b$ for some $i$ (indices mod $N$).

Every move is reversible, and both words joined by a move contain a peak (the moved or recolored peak is a peak
before and after the move). So a word without a peak is isolated. We write $w\sim w'$ when $w,w'$ lie in the same
component.

## 2. Cyclic cancellation

Arrange the $N$ sites on a circle. A **cancellation** deletes two sites $p,q$ such that $q$ is the next
*remaining* site after $p$ in the cyclic order and $(w_p,w_q)=(u_a,d_a)$ for some $a$; we record the pair
$(p,q)$ and call it an **arc** from $p$ to $q$. Cancel until no cancellation is possible.

**Lemma 1 (uniqueness).** The set $S(w)$ of surviving sites and the set $M(w)$ of recorded arcs do not depend on
the order of the cancellations.

*Proof.* Take as state the pair (remaining sites, recorded arcs). Every cancellation removes two sites, so the
process stops. Suppose two different cancellations $(p,q)$ and $(p',q')$ are available in the same state. They are
disjoint: $p$ is an up letter and $q$ a down letter, so $p\ne q'$ and $q\ne p'$; $p=p'$ would force $q=q'$ (both
are the next remaining site after $p$), and $q=q'$ would force $p=p'$ (both are the previous remaining site before
$q$). Removing $p,q$ does not remove any site between $p'$ and $q'$, since there is none, so $(p',q')$ is still
available afterwards, and symmetrically. Both orders give the same state. By Newman's
lemma (local confluence plus termination) the final state is unique. $\square$

Write $l(w)=|S(w)|$ and $m(w)=|M(w)|$, so $N=l+2m$. Let $\sigma(w)$ be the cyclic word formed by the surviving letters
in cyclic site order (the **reduced word**). It contains no two cyclically consecutive letters $(u_a,d_a)$; we call
such cyclic words **reduced**.

**Lemma 2 (structure of arcs).** (a) If $(p,q)\in M(w)$, every site strictly inside the forward interval from $p$ to
$q$ is cancelled, by an arc that lies inside the same interval. Hence arcs are nested or disjoint, and each gap
between cyclically consecutive survivors is a union of arcs and has even length. (b) If $w$ has a peak at $i$, then
$(i,i+1)\in M(w)$. (c) $m(w)=0$ iff $w$ has no peak.

*Proof.* (a) When $p,q$ are cancelled they are consecutive among the remaining sites, so the sites between them were
already removed. Let such a site $r$ have been cancelled together with $r'$; then $r'\notin\{p,q\}$, since $p$ and
$q$ are cancelled with each other. At the time of that cancellation the forward path from the up end to the down
end of the arc $\{r,r'\}$ contained no remaining site, while $p$ and $q$ were still present. This path has $r$ as
one endpoint, and $r$ lies strictly inside the forward interval $(p,q)$; if any part of the path lay outside that
interval, the path would pass through $p$ or $q$. Hence the whole arc, including $r'$, lies inside $(p,q)$. (b) Cancel the peak first and use
Lemma 1. (c) With all sites present, "consecutive remaining" means "adjacent", so a first cancellation exists iff
$w$ has a peak. $\square$

## 3. Behaviour under the moves

**Lemma 3.** Let $w'$ arise from $w$ by a hop at $i$ (moving the peak from $(i,i+1)$ to $(i+1,i+2)$ and the letter $x$
from $i+2$ to $i$, or the reverse) or by a recolor at $i$. Then

1. $\sigma(w')=\sigma(w)$ as cyclic words; every survivor stays at its site, except that in a hop whose letter $x$
   is a survivor, that survivor moves by $\mp2$;
2. $M(w')$ is $M(w)$ with the peak arc moved to the new peak position and, if $x$ is cancelled, with the endpoint
   of the arc of $x$ moved from $i+2$ to $i$ (or back). All other arcs are unchanged.

*Proof.* In both words the peak is an available first cancellation (Lemma 2b). After it is performed, the two
remaining cyclic sequences carry the same letters in the same cyclic order, at the same sites except for $x$.
Continue with the same cancellations and apply Lemma 1. A survivor is never part of a peak, so it can only play the
role of $x$. $\square$

**Corollary 4 (invariants of a component).**

* (I0) If $m(w)=0$, the component of $w$ is $\{w\}$.
* (I1) The reduced word $\sigma(w)$, as a cyclic word, is constant on components.
* (I2) If $N$ is even, every survivor keeps the parity of its site. Survivors alternate in parity around the ring
  (gaps are even, Lemma 2a). Hence the **anchored reduced word** $\alpha(w)$, defined as the sequence of survivors
  read in cyclic order starting from a survivor on an even site, taken modulo rotations by an even number of
  places, is constant on components ($l\ge2$).
* (I3) If $N$ is even and $l(w)=0$, the parity of $W(w)$, the number of arcs $(p,q)$ with $p>q$ (as integers in
  $\{0,\dots,N-1\}$), is constant on components.

*Proof of (I3).* By (I1), $l$ is constant on components, so $l=0$ holds for every word along a path of moves.
$W(w)$ is the number of arcs whose forward path from $p$ to $q$ crosses the bond $\beta$ between
sites $N-1$ and $0$; it depends only on arc endpoints. Consider a hop at $i$, with internal bonds $b_1=(i\,|\,i+1)$
and $b_2=(i+1\,|\,i+2)$. Since $l=0$, $x$ is cancelled, with partner at a site $k\notin\{i,i+1,i+2\}$. By Lemma 3 only
two arcs change: the peak arc covers $b_1$ before and $b_2$ after; the arc of $x$ gains or loses exactly the two
bonds $b_1,b_2$ (if $x$ is an up letter it gains both when $x$ moves from $i+2$ to $i$; if $x$ is a down letter it
loses both). If $\beta\notin\{b_1,b_2\}$, no change. If $\beta=b_1$: the peak contributes $-1$, the arc of $x$
contributes $+1$ (up) or $-1$ (down); total $0$ or $-2$. If $\beta=b_2$: the peak contributes $+1$, the arc of $x$
$+1$ or $-1$; total $+2$ or $0$. Recolor moves change no arc. $\square$

(When $l\ge1$ the hopped letter may be a survivor, which has no arc; then a hop across the bond $\beta$ changes $W$
by $\pm1$, other hops by $0$, and (I3) is not an invariant. It is not needed there.)

## 4. Normal forms

For a reduced cyclic sequence $c=(c_1,\dots,c_l)$ with $l=N-2m$, $m\ge1$, and a site $t$, the **block word**
$B(c,t)$ has $c_1,\dots,c_l$ on sites $t,\dots,t+l-1$ and the peaks $u_1d_1$ on the remaining $2m$ sites
$t+l,\dots,t-1$. Its reduced word is $c$ (cancel the $m$ peaks; $c$ is reduced).

**Proposition 5.** If $m(w)\ge1$, then $w\sim B(c,t)$ for some site $t$, where $c$ is $\sigma(w)$ read from some survivor.
Moreover, for every $c,t$:
$$B(c,t)\sim B(c,t-2),\qquad B(c,t)\sim B(\mathrm{rot}\,c,\ t+1),\qquad \mathrm{rot}(c_1,\dots,c_l)=(c_2,\dots,c_l,c_1).$$

*Proof.* (i) *Free all arcs.* Let $\Lambda(w)=\sum_{(p,q)\in M(w)}(q-p \bmod N)$. If some arc has length $>1$, take one,
$(p,q)$, that contains no other arc of length $>1$. By Lemma 2a its interior is tiled by arcs of length $1$, i.e. it is
a run of peaks; the last one sits on $(q-2,q-1)$. Hop it over the down letter at $q$: that letter moves to $q-2$ and
the peak to $(q-1,q)$. The arc $(p,q)$ becomes $(p,q-2)$; arcs containing $(p,q)$ keep their endpoints; the moved
peak keeps length $1$. So $\Lambda$ drops by $2$. Repeat until every arc is a peak: the survivors are at their sites
and every gap is a run of peaks.

(ii) *Recolor* every peak to color $1$.

(iii) *Collect the peaks.* Number the gaps $g_1,\dots,g_l$, where $g_j$ follows survivor $c_j$ and precedes
$c_{j+1}$ (indices mod $l$), and collect everything in $g_l$. While some gap $g_j$ with $j<l$ is nonempty, its last
peak sits immediately before $c_{j+1}$; the hop $(u_1,d_1,c_{j+1})\to(c_{j+1},u_1,d_1)$ moves this peak to the front
of $g_{j+1}$ and $c_{j+1}$ two sites back. Each hop moves one peak one gap forward and keeps every gap a run of
peaks, so after at most $m(l-1)$ hops all peaks are in $g_l$. (If $l=0$ the word is already $P_1^m$.) The word is
then a block word $B(c,t)$ with $c$ read from $c_1$.

(iv) In $B(c,t)$ the peak on $(t-2,t-1)$ hops over $c_1,c_2,\dots,c_l$ in turn; each $c_j$ moves from $t+j-1$ to
$t+j-3$ and the peak ends on $(t+l-2,t+l-1)$, adjacent to the other peaks. This is $B(c,t-2)$.

(v) In $B(c,t)$ the $m$ peaks hop over $c_1$ one after another, starting with the one on $(t-2,t-1)$. After $m$ hops
$c_1$ sits on $t-2m=t+l-N\equiv t+l$, right after $c_l$, and the peaks occupy $t+l+1,\dots,t$. This is
$B(\mathrm{rot}\,c,t+1)$. $\square$

## 5. The classification

Define the **label** of a word $w$ by:

| case | label $\lambda(w)$ |
|---|---|
| $m(w)=0$ (no peak; *frozen*) | the word $w$ itself |
| $m\ge1$, $N$ odd | the necklace (rotation class) of $\sigma(w)$ |
| $m\ge1$, $N$ even, $l\ge2$ | the anchored reduced word $\alpha(w)$ |
| $m\ge1$, $N$ even, $l=0$ | $W(w)\bmod 2$ |

**Theorem 6.** $w\sim w'$ if and only if $\lambda(w)=\lambda(w')$ (the case being part of the label).

*Proof.* "Only if": Corollary 4 (the case is fixed by $l$, which is fixed by (I1), and by $m=0$ or not).

"If", for $m\ge1$. By Proposition 5, $w\sim B(c,t)$ and $w'\sim B(c',t')$.

* $N$ odd. From $B(c,t)\sim B(c,t-2)$ and $\gcd(2,N)=1$, $B(c,t)\sim B(c,t'')$ for every $t''$; with
  $B(c,t)\sim B(\mathrm{rot}\,c,t+1)$, every rotation of $c$ at every position lies in the same component. Equal
  necklaces therefore give $w\sim w'$.
* $N$ even, $l\ge2$. Using $B(c,t)\sim B(\mathrm{rot}\,c,t+1)$ we may take $t,t'$ even; then $c,c'$ are read from a
  survivor on an even site, and equal anchored words mean $c'=\mathrm{rot}^{2k}c$. Now
  $B(c,t)\sim B(\mathrm{rot}^{2k}c,t+2k)\sim B(c',t')$, using the two relations of Proposition 5.
* $N$ even, $l=0$. $B(\varnothing,t)$ depends only on $t\bmod 2$; $B(\varnothing,0)$ has $W=0$ and $B(\varnothing,1)$ has
  $W=1$ (its only crossing arc is the peak on $(N-1,0)$). By (I3), $w\sim B(\varnothing,W(w)\bmod 2)$. $\square$

The label is computable in $O(N)$ time: cancel linearly with a stack, starting at site $0$; then cancel across the
boundary while the last remaining letter is $u_a$ and the first is $d_a$. Arcs cancelled in this second phase are
exactly the arcs with $p>q$, so $W$ is their number. A canonical representative of a necklace is its least rotation,
found in linear time by Booth's algorithm; for even $N$ apply it to the sequence of consecutive pairs read from a
survivor on an even site. (Without this step the comparison of labels is $O(N^2)$; either way no orbit is
enumerated.)

## 6. Marks and the count of zero modes

**Proposition 7.** A component contains a marked word iff its reduced word has two cyclically consecutive letters
of the form (up, down). For a frozen word this means the word itself contains an adjacent $(u_a,d_b)$. Hence a
component is mark-free iff its reduced word consists only of up letters, or only of down letters, or is empty.

*Proof.* If $w'$ in the component has adjacent $u_a d_b$ with $a\ne b$, neither letter can ever be cancelled: $u_a$
needs its right neighbour among remaining sites to be $d_a$, and that neighbour stays $d_b$ until $d_b$ is cancelled;
$d_b$ needs its left neighbour to be $u_b$, and that stays $u_a$. So both survive and stay consecutive in
$\sigma(w')$, which equals the reduced word of the component (I1). Conversely, if the reduced word $c$ has
consecutive survivors $u_a,d_b$ (necessarily $a\ne b$, since $c$ is reduced), then, for $m=0$, the word is marked;
for $m\ge1$, Proposition 5 gives a block word $B(c,t)$ in the component, and the relation
$B(c,t)\sim B(\mathrm{rot}\,c,t+1)$ lets us replace $c$ by any of its rotations (with a shifted $t$). Choose the
rotation in which this pair is $(c_1,c_2)$ (for $l=2$, $c=(u_a,d_b)$). In that block word the pair is adjacent. Finally, a
cyclic word over up and down letters with no (up, down) consecutive pair is constant in type. $\square$

**Counting.** A mark-free component has one of the following labels.

* Frozen and all up or all down: $2s^N$ words, each its own component.
* $m\ge1$, reduced word all up (or all down) of length $l\equiv N \pmod 2$, $1\le l\le N-2$. Every color sequence of
  such a word is reduced and is realized by a block word. For $N$ odd the labels are necklaces: $\mathrm{Neck}(s,l)$.
  For $N$ even, $l=2j$, the labels are color sequences modulo rotation by two places; reading them as $j$ pairs, they
  are necklaces of length $j$ over $s^2$ letters: $\mathrm{Neck}(s^2,j)$.
* $N$ even, $l=0$: two labels.

Each mark-free component carries exactly one zero-energy state (problem statement), so this gives the formula for
$D_s(N)$ stated at the top.

**Theorem 8 (all components).** Let $F_s(n)=\mu_+^n+\mu_-^n$ with $\mu_\pm=s\pm\sqrt{s^2-s}$; equivalently
$F_s(0)=2$, $F_s(1)=2s$, $F_s(n)=2sF_s(n-1)-sF_s(n-2)$. Then $F_s(n)$ is the number of sequences
$(x_0,\dots,x_{n-1})$ indexed by $\mathbb Z_n$ with no cyclically consecutive pair $(x_i,x_{i+1})=(u_a,d_a)$ (sequences,
not rotation classes), for $n\ge1$, and the total number of components is

$$
C_s(N)=F_s(N)+\sum_{\substack{1\le l\le N-2\\ l\equiv N\ (2)}} G_N(l)+2\,[N\text{ even}],\qquad
G_N(l)=\begin{cases}\frac1l\sum_{d\mid l}\varphi(l/d)\,F_s(d), & N\text{ odd},\\[1mm]
\frac1j\sum_{d\mid j}\varphi(j/d)\,F_s(2d), & N \text{ even},\ l=2j.\end{cases}
$$

*Proof.* Such sequences of length $n$ are closed walks of length $n$ for the $2s\times2s$ matrix $T$ with
$T_{xy}=0$ iff $(x,y)=(u_a,d_a)$, so their number is $\operatorname{tr}T^n$. The span of $\mathbf 1_{\rm up}$ and
$\mathbf 1_{\rm down}$ is invariant, with matrix $\begin{pmatrix}s&s-1\\ s&s\end{pmatrix}$ and eigenvalues $\mu_\pm$;
on the quotient, $T$ acts as $-E$ with $E^2=0$, so it contributes nothing to $\operatorname{tr}T^n$ for $n\ge2$, and
$\operatorname{tr}T=2s=\mu_++\mu_-$. Frozen words are exactly these sequences for $n=N$: $F_s(N)$ components.
For $m\ge1$ the labels are reduced sequences up to all rotations ($N$ odd) or up to even rotations ($N$ even);
Burnside's lemma gives $G_N(l)$, since a word fixed by a rotation is periodic with period $\gcd$ and is reduced iff
its period block is. Every such label is realized by a block word. The balanced labels add $2$ for even $N$. $\square$

## 7. Computer cross-check

* `code/brute.py` builds the move graph exactly as defined in the problem, finds its components with union–find, and
  marks a component if any of its words is marked. `code/brute.c` is a C transliteration of it, used for speed.
* `code/label.py` computes $\lambda(w)$ for every word and asserts: the label is constant on each component and
  different on different components (Theorem 6); the mark status predicted by Proposition 7 equals the brute-force
  mark status of every component; and the $O(N)$ stack cancellation gives the same survivors as repeated deletion,
  with $W$ equal to the number of arcs cancelled across the boundary. This passed for $s=1$, $N=3..12$; $s=2$,
  $N=3..10$; $s=3$, $N=3..7$.
* `code/formula_all.py` evaluates $D_s(N)$ and $C_s(N)$ (Theorem 8 both through $\operatorname{tr}T^n$ and through the
  closed form and the $\varphi$-sums) and compares them with the counts that `label.py` and `brute.c` produce in the
  same run: 23 pairs from the Python search ($s=1$, $N=3..12$; $s=2$, $N=3..10$; $s=3$, $N=3..7$) and 11 pairs from
  the C search ($s=2$, $N=11..13$; $s=3$, $N=8,9$; $s=4$, $N=6..8$; $s=5$, $N=6,7$; $s=6$, $N=6$). All agree,
  including every value in the table of the proposal.
* `review/` contains an independent re-check written by a separate agent from the problem statement and this
  text only: its own union–find in C with a different encoding and both hop directions, and its own Python checks.
  Its counts agree with both formulas for 88 pairs (up to $s=2$, $N=14$; $s=3$, $N=11$, about $3.6\times10^8$ words;
  $s=20$, $N=3$). Its own implementation of the label passes Theorem 6 and Proposition 7 on 82 of these pairs. It also
  checks Lemma 1 on 24,000 random cancellation orders, Lemma 3 and every case of the proof of (I3) on 347,424
  (word, move) pairs, the hop sequences of Proposition 5 (iv)–(v) on 70,040 cases, and steps (i)–(iii) on 2,652
  random words.

Selected values of $D_s(N)$, $N=3,4,\dots,16$:

* $s=2$: 20, 42, 76, 158, 284, 590, 1092, 2266, 4284, 8826, 16948, 34802, 67364, 137794
* $s=3$: 60, 182, 514, 1568, 4504, 13730, 40126, 122036, 359444, 1090454, 3226010, 9770960, 28980464, 87665042

## 8. Relation to the sources

* The problem statement (Physics Commons PC-90609, proposal issue #4601) fixes the move graph, the marks and the
  identity "zero modes = mark-free components" used above.
* Srinivasan, Kundu and Balram, *MacMahon necklaces meet Motzkin spin chains*, arXiv:2612.18751v1, Sec. IV (p. 13),
  leave open which combinatorial structures label the connected classes of the colored Fredkin chain; our labels
  are necklaces (odd $N$) and necklaces of pairs (even $N$), with the balanced sector split by a crossing parity.
* Pronko, *Symmetries of the periodic Fredkin chain*, arXiv:2507.18291v2, p. 5, gives the uncolored degeneracy
  $N+1$ (odd $N$) and $N+2$ (even $N$), with the two balanced classes distinguished by the parity of $a$ in
  $C_{a,a}(N)$. Our formula reproduces these values at $s=1$. Our crossing parity $W \bmod 2$ is the invariant
  that separates the two balanced classes here; we did not prove that it coincides with Pronko's parity of $a$.
