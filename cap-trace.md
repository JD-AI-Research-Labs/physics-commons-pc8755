# Tests supported on a true edge

We use [the cap transfer](caps.md), [graph compactness](cap-graphs.md) and [the local comparison](cap-ratios.md) to prove the following. On a fixed simple polygon with horizontal and vertical sides **in diagonal coordinates**, use consistent even rounding of the supporting lines as specified in the cap transfer. At $a=b=1,c=\sqrt2$, for every sequence of bounded admissible deterministic boundary heights the centered convergence of [the decomposition](split.md) holds with variance parameter $4/\pi$. On subsequences with limiting word statistics on every open side, the uncentered limit has the deterministic trace of [the continuous window rule](continuous.md) there, in the corresponding height convention. Vertices need no trace values.

## 1. Localization before removing the damping

Fix one true lower wall in a band, one of the comparison signs and one of the constant lateral heights. Subtract the lateral height in the algebra. Pass to subsequences with limiting graph entries at both caps and at a full bounded reference end $P_0$ as in (Wall2). Fix a compact subinterval of the open wall. Take a nonnegative test $f$, supported there in the horizontal coordinate scaled to $[0,1]$, with sine expansion
$$
          f(x)=\sum_{k\ge1} f_k\sin(k\pi x),\qquad
          |f_k|\le K e^{-c k^{4/5}} .
$$
There are enough such tests to separate bounded traces. For instance on $(-1,1)$ take $\exp(-(1-x^2)^{-4})$, zero elsewhere, with translations and positive rescalings. At distance $d$ from an endpoint use a complex circle of radius $c_0 d$ for small fixed $c_0$. The real part of $(1-z^2)^{-4}$ is bounded below there by $c_1d^{-4}$ by taking the circle sufficiently small. Cauchy's estimate bounds the $m$-th derivative by $m!(C/d)^m e^{-c_1d^{-4}}\le C^{m+1}(m!)^{5/4}$. Integrate by parts $m$ times with $m$ a sufficiently small multiple of $k^{4/5}$, rounded down, to get the claimed decay. These bumps give approximate identities.

Use the physical matrix $M_f=\sum 2f_k D C_k D^{-1}/(k\pi)$ of (Mix1) and the normalized vacuum evaluation $\langle\cdot\rangle_C$ of (Flat4) with the lower cap. For $a=1,2$,
$$
  \lim_W\langle d\Gamma(M_f)^a\rangle_C
      =\lim_{t\downarrow0} E_C \left(\sum_{k\ge1} f_k Y_k(t)\right)^a ,
                                                                  \tag{Edge1}
$$
where $E_C$ uses the **one-ended** limiting law $\Psi_C(t)\nu$ and the $Y_k$ of [the entrance calculation](entrance.md).

For fixed frequencies the argument for (Mix1) applies to either cap. To justify the infinite sums, after conjugation the one-particle matrices are $V^t C_k V$. From the vacuum one or two such operations with total frequency $j$ cost at most a polynomial in $1+j$ in the sum of absolute coefficients. Indeed for $j<n/2$ only $O(j)$ sites around the central cut can take part in an occupied-to-vacant move, by reflection of the frequency shifts. The vacuum diagonal sum per operation is bounded by the reflection formula, with at most four further changes for the moved particles. For $j\ge n/2$ even counting all matrix entries costs only a polynomial in $j$. At most two particle-hole pairs remain and every changed index is at distance $O(j)$ from the cut. Thus all needed minors are bounded by $K\exp(K j^{3/4})$ by (CG13), uniformly also after damping. The same bound holds on taking the fixed-frequency limits and weighting by the Hermite damping at time $t$. This proves (Edge1) by absolute convergence. The series at positive time represents the ordinary observable, since the one-ended density is in $L^2(\nu)$ and the Gaussian series converges in every finite moment.

## 2. First and second moments of the local test

Define
$$
  b(x)=\sum_{k\ge1}\frac{2f_k}{k\pi}\cos(k\pi x),\qquad b'=-2f .
$$
Put $N$ diagonal, with entries $b$ at the midpoints of the two-step cells on the true wall in coordinates scaled by $1/W$. Away from that segment use $b((i-1/2)/W)$ at step $i$. In particular $N$ is constant on either portion outside the segment, though these two constants may differ. The action of $d\Gamma(N)$ on the cap vector is scalar, with the **same scalar as on the reference**. Indeed through every true marked site the cumulative count is fixed by its prescribed height and the common left height. Thus the counts in each tested cell and to the left and right of the segment are fixed. No deterministic occupation assumption is made at the openings.

Let $R=M_f-N$. As in (Mix3), $|R_{xy}|\le K W^{-1}e^{-c_0|x-y|}$ by the commutator with the sampled $b$. Both $[N,R]$ and $R^2$ satisfy the same bound with $W^{-2}$ and a possibly smaller exponent. Moreover each entry with either coordinate outside a fixed slightly larger compact subinterval is $O(e^{-c_1 W})$. Indeed $D,D^{-1}$ have exponential kernels, and $b$ is constant there on a neighborhood of radius comparable to $W$ in lattice units. Polynomial numbers of such entries, even times products of two projections, are negligible by (CG13).

The determinant expansion for $d\Gamma(M_f)$ now gives the same limiting first moment as for $P_0$. To see this, truncate the displacements in the $R$ term to a fixed $M$, with arbitrarily small error by (Wall1) and exponential decay. Then use (Wall2). In the centered second expression as in [the two-column evaluation](mixed-final.md), the $[N,R]$ and $R^2$ contributions vanish by the bounds just proved. For the other terms one needs the difference of the simultaneous replacement and the product in (Mix5). Again truncate both displacements by (Wall1). For two fixed moves within bounded distance of one another there are only $O_M(W)$ terms, each with a weight $O_f(W^{-2})$.

For separated moves, applying the second one first gives either zero for both coefficients or
$$
      (Q_C)_{tz}\big((Q_{\widetilde C})_{yx}-(Q_C)_{yx}\big)       \tag{Edge2}
$$
for their difference. Here the subscripts denote site indices, and $\widetilde C$ has a bounded local change on the true wall and possibly additional prescribed intermediate vertices. The formula follows from the same column identity as (Mix5) since the affected cells are fixed factors of the cap. Alternatively expand all opening configurations first, with the common sign and sector of the changed local columns. For fixed $t,z$, discard pairs within distance $\delta W$ of the second move at cost $O_M(\delta)$ after summing and normalizing. On the remaining intervals (Wall2) compares both first entries to the **same** bounded reference with mean error $o(1)$, uniformly for fixed $\delta$. To apply it one may cover by a bounded number of intervals of length comparable to $\delta W$ with fixed margins from the change. First let $W$ tend to infinity and then $\delta$ to zero. This proves vanishing of the centered expression.

Consequently as $t\downarrow0$ the one-ended statistic in (Edge1) tends in mean square to $\int fU_0$, where $U_0$ is the trace for $P_0$ by (Mix1) and the bounded-wall theorem. Restore the constant lateral height on both sides. By [the bounded trace result](bounded.md) and [the local formula](continuous.md), this restored number depends only on the common wall data in a neighborhood of the support. In particular it agrees for both comparison signs, both choices of the lateral levels and any completions of the bounded reference, on a subsequence with convergent local laws.

## 3. From a single end to the physical polygon

For the band with both caps write $t_*$ for its limiting duration and fix $s=t_*/2$. Use the Gaussian transition from [the entrance calculation](entrance.md) to couple the one-ended laws at $t<s$ and $s$. Weight the pair by
$$
      \frac{\Psi_{\rm top}(t_*-s)(g(s))}
        {\int \Psi_{\rm top}(t_*-s)\,\Psi_C(s)\,d\nu}.
$$
This variable is nonnegative, integrable with mean one, and has the same distribution for all $t<s$, by (Ferm9)–(Ferm10) and the positive limiting overlap. By the semigroup relation the resulting law at $t$ is exactly the two-ended law of (Ferm10). Truncating the weight at a large fixed constant transfers convergence in probability of our statistic as $t\downarrow0$ to that law. This step requires no bounded trace or even function-valued trace on the openings.

At fixed $0<t<t_*$ this two-ended statistic is the limit of the actual **modified** zigzag height average
$$
                    W^{-1}\sum_{i=1}^{W-1}h_i f(i/W).             \tag{Edge3}
$$
This follows first for sine polynomials by summation by parts and (Ferm10), restoring the lateral height. For general $f$ above, truncate its sine series. The error in the lattice average has $L^2$ norm bounded by a constant times the uniform tail, by [the interval moments](disks.md) on the original band with the side factors. For the limiting Gaussian series convergence in probability persists under the integrable density in (Ferm10). Thus (Edge3) tends to the same constant in probability in the successive limits. The physical average lies stochastically between the modified upper and lower versions by [the cap comparisons](caps.md), since $f$ is nonnegative. It has the same convergence and uniformly bounded moments of order four, so the convergence to that constant holds in mean square in the sense of a successive limsup. All assertions at fixed $t$ allow integer row indices with $r/W\to t$.

Here are details connecting the rows to the macroscopic field. Normalize the horizontal scale to one, so the zigzag at row $r$ is at vertical coordinates $2r/W$ and $(2r+1)/W$. Average (Edge3) over $r$ with smooth nonnegative weights of total one proportional to a fixed bump of $r/(W\eta)$ supported in $(1,2)$. At fixed small $\eta>0$ the limit is the field on the corresponding interior test with horizontal density $f$ and vertical probability density supported on $(2\eta,4\eta)$. Indeed each lattice site occurs once per pair of successive levels and its area is $2/W^2$ in these coordinates. Replacing the smooth density by these discrete weights incurs an $O_\eta(1/W)$ error in the test values per unit area. The pointwise logarithmic moment estimate of [the disk bounds](disks.md) makes the resulting error vanish. This argument also allows the affine position and scale of the band to converge without a specified rate: the error from changing a smooth compact test by $o(1)$ in sup norm on a fixed interior compact tends to zero by positive association and bounded means, using a fixed nonnegative smooth majorant and [the decomposition](split.md).

The mean-square error of this average tends to zero as $\eta\downarrow0$ after the mesh limit. Indeed Jensen bounds it by the maximum row error on the indicated range. At each fixed $\eta$ a subsequence realizing the limsup has a further subsequence with converging row fraction $t\in[\eta,2\eta]$, so the preceding stochastic bounds apply. In the limit field the Dirichlet Gaussian part of this test vanishes in mean square. Its Green kernel tends to zero at distinct horizontal points on the straight edge and is bounded above by a constant plus the integrable logarithm of inverse horizontal separation, by comparison with an enclosing disk. The bounded harmonic part tends in these averages to its boundary trace by almost-everywhere nontangential convergence. Hence the trace integral is almost surely $\int fU_0$.

Use countably many such bumps and then every open side. The finitely many vertices have harmonic measure zero. The bounded harmonic part is thus the deterministic harmonic extension of the traces of the bounded reference ends. Weak subsequential compactness of the local word laws and [the decomposition](split.md) complete the proof, including moments and the distinct-point assertions.
