# Local averages on arbitrary bounded diagonal walls

Use the plus transfer and its physical projection $Q=E(LE)^{-1}L$ from [the rank comparison](rank.md). The common lateral height may be any bounded even value. All estimates are uniform for one fixed bound on the absolute heights. The same results hold for the minus transfer by reflection. Measure distances along the wall in pairs. We allow specified values of some intermediate odd sites of the initial zigzag, called pins. For an admissible pin in a single pair, replace the standard sum column by the designated coordinate vector. The notation $Q$ uses the resulting columns. Fixed-pin assertions here are about projections and normalized leading determinants.

## 1. Comparison at one width

Suppose two bottom profiles at the **same width** coincide at the even sites of a block of $R$ consecutive pairs, including the two ends of the block. The two profiles can carry arbitrary admissible pins outside the block. For each pair $j$ in the middle third, test entries $Q_{yx}$ with both pairs within a fixed distance $M$ of $j$. Allow additional pins anywhere within this distance, identical on both profiles. The choices of such local pins can vary with $j$. Then
$$
      \sum_{j\ {\rm in\ middle\ third}}
           \max_{x,y,\ {\rm local\ pins}}
                 |Q_{yx}-\widetilde Q_{yx}|\ \le C_M .             \tag{Ferm45}
$$
We take $R$ sufficiently large depending on $M$. We can even maximize over exterior profiles and exterior pin choices separately for each summand, with the common block fixed. The same estimates hold for local probabilities of a specified odd pattern under the ground law, namely the limit with a distant flat end.

**Envelopes.** Start with one unpinned reference end exhibiting this block. Outside the block it can, for example, be the first profile without its pins. Raise the exterior as in [the rank comparison](rank.md), using two cuts near the first and last eighths of the block. Repeat a fixed number of times, moving both cuts slightly inward each time. This gives an upper profile $P_+$ without pins. To see admissibility, at a left cut $l$ require $v_{l-1}\le v_l$, and at a right cut $r$ require $v_r\le v_{r-1}$. These can always be arranged by moving a bounded number of sites farther inside the original unchanged data, since a strictly monotone run has bounded length. Take enough steps so that outside the common block all upper heights exceed the prescribed height bound by at least four, including the two corners and the common lateral height. Inside the block all changes are upward. Construct $P_-$ in the opposite direction. These envelopes are the same for all comparisons using the given block. Every exterior pin lies between every possible pair of corresponding lower and upper values. For finite rectangles use the respective lateral levels also on the distant ends.

Apply [the uniform block estimate (Ferm41)](packet.md) to each step and sum. Its hypotheses hold with the tested pairs a fixed positive fraction of $R$ away from both cuts and the two ends of the strip. One can use finitely many smaller middle subintervals if needed. Thus
$$
      \sum_{j\ {\rm in\ middle\ third}} D_j \le C_M,\qquad
      D_j=\max_{x,y\ {\rm within}\ M+3\ {\rm of}\ j}
                               |Q(P_+)_{yx}-Q(P_-)_{yx}|.
$$
The rest of the proof passes these estimates from the envelopes to the two requested projections.

**Local determinants.** On either unpinned envelope consider a change of even heights by two on an interval in the tested window, in either direction when admissible, or no change. Optionally require particular odd values at a bounded number of local sites after the change. The new leading determinant divided by the original one, in absolute value, is a uniformly bounded Lipschitz function of the indicated local block of entries of the original projection. The function can be taken identical for the two envelopes. The ratio is also bounded below by $c_M>0$ for every admissible local pattern. Here and below a pattern includes only admissible pins at pairs of count one, with forced values at other pairs understood.

For details, choose a local coordinate left inverse $T$ of the standard end matrix $E$, taking the left coordinate on a sum column and the corresponding coordinates on a full pair. Thus $TQ=(LE)^{-1}L$. The two column lists agree outside the changed block since the total count on the block is unchanged. The determinant ratio is the absolute determinant replacing just the affected columns, using rows of $TQ$ at their slots evaluated on the new columns. This is a fixed-size determinant of linear combinations of local entries, uniformly bounded by [flat windows §3](flat-windows.md). The lower bound follows from bounded-site repair as in [Jensen §1](jensen.md). Multiple new pins can be imposed successively since allowed intermediate heights can be chosen independently given the even data as far as admissibility is concerned. Indeed any such zigzag has unit increments, so the distance bound along it follows from the horizontal coordinate difference. Against the sides use the corners. The finite rectangle can be arbitrarily tall. Each further repair retains the previous pins by admissibility.

**Order of the ratios.** For the moment impose only the exterior pins on the compared profiles. With no new local pin, the ratio for raising the interval is increasing in the exterior profile. For lowering it is decreasing. This is the cross-product comparison of [flat windows §2](flat-windows.md), applied before passing to the ground determinants. The meet and join preserve the restrictions needed on each side because even all possible values at the exterior pin locations under the envelopes are ordered relative to the pins. Thus every such ratio lies between the two envelope ratios and they differ by at most $C_M D_j$.

For the conditional probability of an odd pattern use the same local even change in all profiles, possibly the identity. Ordinary stochastic order applies between the two envelopes and any one of the tested profiles with exterior pins. Under either envelope the new one-site probabilities are quotients of the local determinants just estimated. Their differences are at most $C_M D_j$ by the lower bounds. In an ordered coupling the probability of any disagreement among the finitely many tested odd sites is bounded by the sum of the one-site marginal differences, because at each site there are at most two common possible values. This controls the difference of the probabilities for every pattern, in any two intermediate laws, by $C_M D_j$ after changing the constant. Conditioning further on given local pins is harmless. Their probability is bounded below for admissible patterns by the same repair, since all exterior pins are distant. All probability statements pass to ground determinants by the leading-minor limit in [subexp §1](subexp.md), which also works for pinned columns by the common sign.

Finally $Q_{yx}$ is zero if no column contains $y$. Otherwise it is the signed determinant ratio for replacing that column by the coordinate at $x$. For distinct pairs this gives either zero from duplication or the even interval change with possible source and target pins. Removing a coordinate from a full pair leaves a restricted single. Inserting a coordinate next to a sum gives a full pair with determinant of modulus one. In the same pair there is only a possible pin change or a constant. The sign depends only on the local column lists since the relative slot counts do. Thus every nonzero entry is, up to sign, an unrestricted interval ratio times a conditional pattern probability divided by the original local pin probability, with the exterior pins kept throughout. The bounds above give a difference at most $C_M D_j$, proving (Ferm45).

## 2. Passing from one width to another

Fix a bounded Lipschitz function of a fixed window of projection entries, allowing any fixed finite list of local pin choices, and of the even heights in that window. Denote the resulting statistic at index $j$ by $F_j$. Lipschitz here concerns the entries only, with the discrete local pattern fixed. A local rule using a pin can be defined separately for each pattern on which it is admissible. We give the precise finite-window approximation. It holds in particular for any individual entry at fixed offsets. The actual inputs now have no pins except those used in the local test.

Fix a sufficiently large integer $r$ and a center $i$. Use the actual word on the block of $6r$ pairs from $i-3r+1$ to $i+3r$, with all $6r+1$ even heights. Attach ramps at both ends, moving by two towards zero at each step until zero is reached. Use zero everywhere else, including on both lateral walls. In a long chain with the center far from both corners this is an admissible bottom word. On this auxiliary word take the average of $F_j$ on $i-r<j\le i+r$, using the common local heights. Let $F^{[r]}$ be the limit of that average as the center's distances from **both** corners tend to infinity. This is a bounded function just of the $6r+1$ heights.

Here is why the limit is unique. At the flat zero word the matrix $H=(LE_0)^{-1}L$ acts identically on sum columns in pair coordinates. On difference columns its entries are the two sine coefficients from [flat windows §1](flat-windows.md) with the fixed row and column signs. At fixed relative positions the difference-index coefficient has a Riemann integral limit. The sum-index term tends to zero by [plateaux §1](plateaux.md), since the index recedes from both endpoints $0,2n$. The residual sign depends only on the relative positions, as seen also by undoing the two alternating column signs in (Ferm23). Thus every fixed block of $H$ has a common bulk limit. The modified end matrix, including optional local pins, differs from flat on finitely many columns and sites for each fixed $r$. Its total count on that segment is unchanged. The local update for its projection is obtained by inverting the changed block of $H E_{\rm new}$, since all other columns are coordinate columns. The absolute determinant of this block is bounded away from zero for fixed $r$ by the bounded-site repair, uniformly in width and position. Thus the local entries have unique limits. This proves existence of $F^{[r]}$, uniformly for all patterns at fixed $r$ since there are finitely many. Boundedness uniformly in $r$ follows from the original uniform bounds for fixed displacements and local pin probabilities.

For every continuous real $g$ on $[0,1]$,
$$
 \limsup_{n\to\infty}
 \left|\frac1n\sum_{j=1}^n g(j/n)
          \left(F_j-F^{[r]}((v_{j+h})_{|h|\le3r})\right)\right|
                      \le \frac{C_F}{r}\int_0^1 |g(x)|\,dx .    \tag{Ferm46}
$$
Tests meeting an end can be set to zero. First replace each $F_i$ in the weighted sum by the average of the **original** statistics on $i-r<j\le i+r$. At fixed $r$ the difference tends to zero by uniform continuity of $g$ and counting the occurrences of each term. At each center replace that average by the corresponding average on the auxiliary wall at the **same width**. Its error is at most $C_F/r$ by (Ferm45). The finitely many exceptional locations near the corners do not affect the limit. Finally use the bulk limit at fixed $r$ just proved. This proves (Ferm46).

In particular, this argument never requires uniform conditioning of the modified flat matrix as $r$ increases. To compare averages on a long common segment at different finite widths, use this same averaging proof restricted to the segment. Only $O(r)$ positions near its ends are lost at fixed $r$, and the bulk limits apply away from the segment ends, even when the segment fills either chain. For any sequence of segment lengths tending to infinity the limsup of the absolute difference of the two averages is thus at most $2C_F/r$ for every fixed large $r$, hence zero. This also applies to exterior pins outside the common segment, by (Ferm45).

## 3. Reading the trace from the local word law

Assume the empirical convergence (D23) of [the local formula](local.md), with limiting law $dx\,\mu_x$. No angle assumption is made. For any fixed statistic above put
$$
     \overline F(x)=\lim_{r\to\infty}\int F^{[r]}(v)\,\mu_x(dv)
                                  \quad\text{in }L^\infty(0,1).
$$
Indeed, for two values of $r$, (Ferm46) and (D23) bound the pairing of the difference by $C_F(1/r+1/r')\int|g|$ for every continuous $g$, proving the Cauchy assertion. Equation (Ferm46) also identifies the limit of the original weighted averages with $\int g\overline F$.

Take the whole-line operator $K=\Delta+[D,X]D^{-1}$ in [local §1](local.md). For $m\ge1$ use the statistic
$$
     F_{m,j}=v_j-\sum_{y\in\{2j-1,2j\}}
                         \sum_{|x-y|\le m} Q_{yx} K_{xy}
$$
on the unpinned wall. With heights in their original units the deterministic trace is
$$
                       U(x)=\lim_{m\to\infty}\overline F_m(x)
                                    \quad\text{in }L^\infty(0,1).
                                                               \tag{Ferm47}
$$
In fact the whole-line matrix and its finite version have exponential decay and agree to $o(1)$ in fixed bulk windows by [local §2](local.md), or by their convergent power series. The projection entry bounds of [flat windows §3](flat-windows.md) therefore make the truncated tails uniformly exponentially small. This proves that the displayed limit exists by the same test argument. For every fixed sine test its integral is the limit of the physical averages by (Ferm19) and the entrywise expansion of [plateaux §3](plateaux.md). These calculations require just the stated decay bounds, since only exponentially localized errors have to be summed against the projection. For a common nonzero lateral height subtract it in the transfer and add it back in the trace and the first term of $F_{m,j}$. Completeness of the sines and [the deterministic trace theorem](bounded.md) give (Ferm47). Thus the empirical laws determine the entire trace and in particular give uncentered convergence if the laws on both ends converge and the lateral height is fixed.

## 4. A uniform rate for the trace formula

For single unpinned projection entries the cost in (Ferm45) is bounded by a fixed polynomial in $1+M$. Here we use [the polynomial bound (Poly1)](polynomial.md). In the envelope comparison the sum of $D_j$ has polynomial cost by [rank §3](rank.md), using one extra factor $O(1+M)$ to allow all row locations within distance $M$. If $M$ exceeds a sufficiently small fixed fraction of $R$, the assertion follows directly from (Poly1) by counting the $O(1+M)$ tested pairs.

To verify the remaining losses for smaller $M$, only one interval move of length at most $2M+1$ and at most two single-pair pins at its ends are needed, by the last paragraph of §1. In the envelope determinant computation the interval move changes just the counts at the two ends of the interval. All intervening pair columns are unchanged, possibly shifted in the ordered list. Permute the new columns to align these common columns before taking the absolute determinant. Thus only boundedly many replacements are needed even with the two pins, using linear combinations of local entries with bounded coefficients. By (Poly1) the entries at displacement $O(1+M)$ are polynomially bounded. The determinants consequently have polynomial Lipschitz bounds, and the unpinned ratios have polynomial reciprocal bounds by applying (Poly1) to the reverse interval changes. These suffice for all the one-site probabilities on the changed profiles. The probability of either choice at a single is bounded below by the fixed-site repair. Thus the closure under local pattern tests needed for the unpinned entries introduces only polynomial costs.

It follows that in (Ferm46) **the constant can be taken independent of $m$ for $F_{m,j}$**. For precision, define $F_m^{[r]}$ on every auxiliary window as in §2 even when $m$ exceeds the window radius. For displacements up to a sufficiently small fixed fraction of $r$, apply the preceding polynomial estimate at each displacement and sum it against the exponential decay of $K$. Larger displacements cost $O(e^{-c r})$ by (Poly1) separately on each wall. At fixed $m,r$ finitely many corner positions can still be discarded before the width limit. Thus summing the errors in (Ferm46) gives the claimed uniform constant. Letting $m\to\infty$ on the finite-window functions is uniform by the same tail bound. With $\Phi^{[r]}=\lim_m F_m^{[r]}$ we obtain
$$
          \left\|U(\cdot)-\int \Phi^{[r]}(v)\,\mu_{\cdot}(dv)
                    \right\|_{L^\infty(0,1)}
                              \le C/r .
$$

Another consequence concerns two actual profiles at a given width differing at $m$ even sites. For
$$
             F_{\infty,j}=v_j-\sum_{y\in\{2j-1,2j\}}
                            \sum_{1\le x\le 2n} Q_{yx} K_{xy}
$$
one has
$$
  \sum_{j=1}^n |F_{\infty,j}-\widetilde F_{\infty,j}|
           \le C(m+1)\big(1+\log((n+2)/(m+1))\big).
$$
Indeed on the middle third of every common block the sum costs $O(1)$ by the preceding estimates. Within a run of $d$ common sites cover positions at distance between $s$ and $2s$ from the nearer endpoint for dyadic $s\ge1$ by the middle thirds of a bounded number of blocks of length comparable to $s$ contained in that run. For instance take centers spaced by $\lfloor s/10\rfloor$ with radii $\lfloor s/2\rfloor$, using the entry bound directly at bounded $s$. This costs $O(1+\log(1+d))$ per run. Sum by concavity over at most $m+1$ runs and use boundedness on the differing sites. In particular $o(n)$ changes give a vanishing averaged absolute difference.
