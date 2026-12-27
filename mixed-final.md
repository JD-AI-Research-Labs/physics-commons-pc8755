# Deterministic traces for mixed zigzags

With $a=b=1,c=\sqrt2$, use the deterministic mixed end constraints of [the input estimates](mixed-input.md). Then both comparison signs have the **same deterministic entrance trace** along every common extraction with convergent graph entries. In the physical rectangle with the ordinary weights the centered conclusions of [the decomposition](split.md) hold. They also hold when **all four** sides carry mixed words, with the compatibility and geometry described in §4.

## 1. Reducing the moments to local changes

First keep both lateral heights equal. Work in a single comparison sign and subtract the lateral height. Write $h_j$ for the marked heights on $0,\ldots,W$, filling a missing height by the arithmetic mean of the two neighboring marks. This gives a deterministic interpolated word, with no restriction that the interpolated heights have the lattice parity. For each step $j$ put $X_j=j-1/2$ and let $\Delta_j$ be $X_j$ minus the midpoint of its cell in the spatial coordinate. Thus $\Delta=0$ on one-step cells and $(-1/2,1/2)$ on two-step cells. Use
$$
          K=\Delta+[D,X]D^{-1}
$$
where $X,\Delta$ denote the corresponding diagonal matrices, with the full $D$ of the transfer. With $f,M_f$ as in (Mix1), let $N$ be diagonal with
$$
             N_{jj}=\sum_k\frac{2f_k}{k\pi}
                    \cos\!\left(\frac{k\pi}{W}(X_j-\Delta_j)\right).
$$
Every column of $E_P$ is an eigenvector of $N$. Put $R=M_f-N$. The Taylor estimate (D26) with the entrywise version of [plateaux §3](plateaux.md) gives
$$
 R_{xy}= -\frac{2}{W} f(y/W) K_{xy}
                 +O_f\big(W^{-2} e^{-c_0|x-y|}\big).                \tag{Mix3}
$$
Only the choice of cell midpoint changes, and evaluating $f$ at $y/W$ instead of $X_x/W$ is covered by the same error after a decrease in $c_0>0$. The entries of $K$ decay uniformly exponentially.

The scalar from $d\Gamma(N)$ on the starting vector equals
$$
            W^{-1}\sum_{j=1}^W h_j f(j/W)+o(1).
$$
Indeed replace each midpoint cosine by its average over the step coordinates in that cell, at cost $O_f(W^{-2})$ per particle. Spreading the prescribed count evenly through each cell gives occupancy $(1+h_j-h_{j-1})/2$ at step $j$. For a single cosine the constant part sums to zero, and summation by parts gives coefficient $2\sin(k\pi/(2W))/(k\pi)$ on each interior height times its sine. The two endpoint heights are zero.

Apply the mixed estimates [(Pin1) and (Pin5)](mixed.md). By (Mix1) and (Mix3), with the original lateral level restored in the $h_j$,
$$
       E\int_0^1 U(x)f(x)\,dx
         =\lim_W \frac1W \sum_{j=1}^W f(j/W)
                   \big(h_j-2(QK)_{jj}\big).                    \tag{Mix4}
$$
Adding a common even constant has no effect on $Q$ or $K$.

## 2. A vanishing second centered moment

As in [flat windows §4](flat-windows.md), commute the diagonal insertion to the input side. The $R^2$ and $[N,R]$ terms in the centered determinant evaluation are $o(1)$ by (Pin1) and their $O_f(W^{-2} e^{-c_1|x-y|})$ entry bounds. For $R_{xy}R_{zt}$ the simultaneous replacement coefficient and the product coefficient are
$$
        A_{yx,tz}=Q_{yx}Q_{tz}-Q_{yz}Q_{tx},
                  \qquad B_{yx,tz}=Q_{yx}Q_{tz}.                 \tag{Mix5}
$$
Here $A$ includes a zero for two replacements of a single column. Both coefficients are bounded polynomially in $1+|x-y|+|z-t|$, with no dependence on the distance **between** the two moves. For $B$ this is (Pin1). When the intervals of steps between the two respective endpoints, enlarged to whole cells, meet or touch, apply (Pin1) to all four entries. Otherwise the determinant for $A$ implements two separate moves, changing the marked heights by two on disjoint intervals whenever a change occurs. A nonzero move within a cell can also just restrict an intermediate height. The changed counts are admissible separately, and the extra restrictions from the endpoint cells cost at most one by the common sign of the leading minors. Use (Pin1) on the two moves in succession with the enlarged height bound. This proves the claimed polynomial bound.

Exponential decay now allows both displacements to be truncated at any sufficiently large fixed $M$, at arbitrarily small cost uniformly in the width. We show that
$$
    W^{-2}
    \sum_{\substack{|x-y|\le M\\ |z-t|\le M}}
                     |A_{yx,tz}-B_{yx,tz}|\longrightarrow0 .      \tag{Mix6}
$$
Fix $t,z$. For a first move far from the second one, the second replacement is either locally impossible, in which case both coefficients vanish, or it gives a new mixed end $\widetilde P$. This is an ordinary cell-column operation. A sum receiving a coordinate becomes a full pair, an occupied pair losing a coordinate leaves a prescribed single step, and every new restriction can be represented by an extra mark. Replacing within a sum by a coordinate fixes its intermediate height. Up to the corresponding signed factor, the new columns can be put in standard order without altering the untouched cells. Thus
$$
            A_{yx,tz}= Q(P)_{tz}\,Q(\widetilde P)_{yx}.
$$
Indeed use the second replacement first in the two-column determinant. Any permutation and basis change needed there is common to the numerator and denominator for the first move. Local impossibility here means a zero source row or linearly dependent destination columns, which remain so under a disjoint move.

Outside one block of $O(1+M)$ steps $P,\widetilde P$ agree on all marks and heights. On either side of that block sum the first-entry discrepancies by (Pin5). To see the cost, divide the common interval into dyadic distance ranges $s$ to $2s$ from its nearer endpoint. Cover each by the middle thirds of a bounded number of blocks of length comparable to $s$ lying inside the common interval. The bound is $O_M(1)$ per range, using (Pin1) at small distances. This gives $O_M(1+\log W)$ for the sum over $x,y$ at fixed $t,z$, including the bounded number of nearby moves by (Mix5). There are $O_M(W)$ choices for $t,z$. This proves (Mix6).

By (Mix1) the variance of $\int U f$ therefore vanishes, first taking the width limit and then removing the displacement cutoff. A countable complete set of sine tests shows that $U$ is deterministic as an $L^\infty$ profile. This argument uses no quantization or restriction on the height range.

## 3. Comparison signs and the physical law

For a fixed sign, if two bounded mixed ends of the same width agree outside bounded neighborhoods of the corners, their traces agree. Indeed apply (Mix4), truncate the exponential tails uniformly by (Pin1) and use the same common-interval sum from (Pin5) as in §2. Both the interpolated word and $\Delta$ agree away from the corners. The finite-width commutator is identical for the two inputs.

Given the original end, increase both lateral heights by two and adjust a bounded number of vertices at the ends. For example take the maximum at each mark of its original height and the two cones from the raised corners decreasing at unit speed. This preserves admissibility and the parity. Keep the same marked set. Use the minus sign with these raised sides, and a flat far end at their height. This dominates the plus law with the old sides and flat far end at the old level. Indeed at every first or last interior odd site adjacent to a side, even the smallest allowed value in the raised system is at least the largest in the old one. Condition on these sites as in [two levels §2](two-level.md). The extra factors are constant and the remaining prescribed data are ordered, so the comparison follows from the lattice condition. Take the positive-time and then the entrance limits on nonnegative sine polynomials. Since raising the corners leaves the minus trace unchanged, the plus trace is at most the minus trace. The reverse order follows immediately at equal sides from the one-site fields. Testing nonnegative sine polynomials suffices by the density argument in [entrance §1](entrance.md).

At finite aspect ratio the opposite end preserves the deterministic trace by [mixed input §2](mixed-input.md). The physical law lies between the two modified ones by the same side fields. Thus the nonnegative sine averages converge to the common deterministic trace integrals in probability in the iterated limit of mesh and then distance to the end. The midpoint estimate and the nonnegative-covariance argument of [two levels §3](two-level.md) apply by [mixed input §3](mixed-input.md). The physical trace there is this same function. The other end follows by time reversal.

For the lateral sides one can compare in the same full rectangle with ordinary physical laws, keeping the side levels fixed and taking high and low even plateaux with the extreme ramps of [mixed input §1](mixed-input.md) at **both** ends. All possible completions are ordered at both zigzags in the required directions. The side traces in the two comparison laws are the constant side heights by [the constant arc comparison](arcs.md). Pass the order to harmonic parts by interior harmonic measures and then to the sides as in [all sides §2](all-sides.md). This pins both physical side traces. The centered conclusion follows by (S1)–(S2).

## 4. All four mixed sides

Take the full rectangle with both lengths even, so all four corner sites exist. Prescribe bounded mixed zigzags along all four sides, always stepping one unit inward on the odd positions. Assume joint admissibility and prescribe the four corners. No compatibility beyond joint admissibility is required where zigzags meet. Translate once to have even heights at the corners.

Fix the bottom. Keep just its marked set as end data for each of two comparisons and use constant even heights $\pm M$ on both lateral sides and the top, taking $M$ beyond the absolute bound by at least ten. At the marked sites of the bottom take the maximum of the original datum and the two unit-slope cones from the bottom corners at value $M$ for the high comparison. Use the minimum with the increasing cones from $-M$ for the low comparison. These words are admissible by the parity and graph distance bounds, and agree with the original bottom data except at bounded distance from its ends.

The two physical comparisons bracket the original pinned law. In fact at every prescribed site of one of the other three zigzags all possible comparison values lie within one of the corresponding high or low constant, by distance from the side. Conversely every original value on one of those three sides is bounded by the data bound plus one since gaps in the marks are at most two. The remaining bottom marks are ordered. Thus meet and join preserve all constraints, including any near the corners. The same coupling (Mix2) and interior proof apply to pins on four sides, since the four zigzags still lie within one step of the outer boundary and all boundary sites remain bounded.

Section 3 applies to the two comparisons with exactly the same central marked word. Hence their bottom traces coincide. Testing the stochastic order on compact harmonic measures and then at the bottom, as above, gives the same deterministic physical trace with all four mixed inputs. Repeat for each side. This proves the assertion for these lengths.

The physical conclusion extends to **arbitrary integer side lengths** with the same rule between the first and last actual face centers on each side, assuming those two sites are marked. Use the cut in [all sides §1](all-sides.md) separately for each chosen side, shifting heights by a common zero or one in those coordinates. In applying [mixed input §3](mixed-input.md) before the cut, use as $h^0$ the ordinary alternating boundary values zero and one with the same parity. The argument for (Mix2) needs only a uniformly bounded ordinary reference, the arm bound follows again from A (47), and the shifted Gaussian bounds for compact tests follow by the comparison of [even §2](even.md) for that reference.

On the even rectangle retained in this cut, make the two comparisons above for the chosen bottom. Every other retained mark from the original three opposite or lateral zigzags is on, or within one step of, a new opposite or lateral wall. All original heights on those new walls and all deleted heights are bounded by the data bound plus two, since only one layer on each of three sides can be removed. Condition on the deleted sites. In the upper comparison every possible value at a retained off-bottom mark from those other zigzags is at least $M-1$, and the new three constant walls have value $M$. Ordered bottom prescriptions and these bounds suffice for meet and join on common interactions. For each cut square with three retained sites the omitted value is below both adjacent comparison values by at least one, so the extra interaction comparison is exactly that of [even §2](even.md). Squares with fewer retained sites touch only the three new walls and therefore do not change under meet on the old sample. The reversed argument gives the lower order. The original chosen zigzag is retained, and the two comparisons have the same central marked word on it. Passing to the trace as before proves the extension.

When all interior marked sites are exposed by deleting the corresponding unmarked outer sites, one obtains the ordinary cut-domain interpretation of [mixed input §4](mixed-input.md), provided the deleted stars at corners do not interfere. In particular this holds when there are no deletions within two steps of a corner and every prescribed odd vertex is adjacent to a deletion.
