# Local straight edges and rectilinear polygons

Fix $a=b=1,c=\sqrt2$. We combine [the overlap estimate](overlap.md) and [the transfer estimate (E3)](ends.md) with a bound on random end rows. The result applies in particular to any fixed bounded simple rectilinear polygon approximated by ordinary coordinate rounding. More precisely, move the finitely many distinct supporting horizontal and vertical lines to lattice lines converging to them and take the faces enclosed by the resulting polygon. Each shared supporting line is moved just once. Use the face-domain convention of [the decomposition](split.md), so the outside row of face centres is the row bearing the prescribed data.

**Polygon result.** For every uniformly bounded admissible deterministic boundary profile the centred limit is $\sigma\Gamma^D$, with $\sigma^2=4/\pi$, in all senses of (S1)–(S2). Whenever the discrete wall heights tend weak-* on the sides to a profile, the uncentred limit adds the deterministic harmonic extension of this profile. Use equally spaced piecewise constant interpolation along the sides, disregarding a bounded number of corner sites.

In fact the trace conclusion is local. Suppose, after a lattice rotation if needed, there is a band of faces with coordinates
$$
      0\le i\le W,\qquad 0\le t\le T ,
$$
whose two side columns have no neighbours in the domain immediately to the left of the first column or immediately to the right of the last. More precisely this is required at every $t$ on the respective sides. The bottom and top need not be boundary rows. Suppose this band converges to a rectangle of positive finite dimensions with its open interior in $D$. Suppose an open interval of its bottom is an actual straight wall, both in the limit and on every compact subinterval for all small meshes, with prescribed local profile tending weak-*. Then that interval has the deterministic trace given by the weak-* limit, regardless of the domain and data elsewhere. The same holds for finitely or countably many such windows on any one subsequence. Here and below a straight limit wall means that locally the domain is on its inner side only.

## 1. Uniform moments of row averages

Consider any segment of $m$ consecutive faces with at least one endpoint at the wall, along a lattice row in a finite simply connected grid domain with prescribed heights bounded by $K$. For every fixed finite $p\ge1$,
$$
  \left\|\frac1m\sum_{i=1}^{m} w_i h_i\right\|_{L^p}
       \le C_{K,p}\max_i |w_i|                                      \tag{F9}
$$
for deterministic real weights. We first work locally, without imposing an endpoint at the wall. Consider an auxiliary segment starting at a point of wall distance $d$ and of length $\lfloor d/8\rfloor$ lattice spacings.

Take a sequence of such local segments at distances $d$ tending to infinity. After rescaling by $d$ and rooting near the starting point, extract a subsequence of domains converging in the Carathéodory sense to a proper simply connected domain. Indeed the conformal radii are bounded above and below by the distance normalization and Koebe's theorem, and one uses normality of the inverse disk maps and the kernel theorem. Use Euclidean distances here. Changing a lattice vertex specification to the adjacent face changes the distance by a bounded amount. The normalized measure of a fixed line interval of length $1/8$ extending along the given row from the root is a compact finite-energy test. Its height average is tight by [split §§1–2](split.md), taking the root at the exact starting centre. This reasoning is invariant under lattice translations and under the choice of the parity class. Endpoint overlaps in replacing the integral by the corresponding discrete average give a bounded deterministic error by the unit-step bound and $|h|\le K+O(d)$ throughout this interval. The midpoint inequality (S4) gives uniform moments of every order on this subsequence. A subsequence contradiction gives the corresponding uniform bounds for all such line intervals with large $d$. For bounded $d$ use the unit-step bound directly.

By height FKG all pair covariances are nonnegative. For any subsegment of the auxiliary segment the variance of a sum with weights of absolute value at most one is at most that of the full unweighted sum. The means of individual heights are uniformly bounded by $K$, by Lemma 4.2 of [Averous et al.](https://arxiv.org/pdf/2610.07454). Thus the weighted sum divided by $1+d$ has a uniform second moment. Apply (S4) again with total variation bounded to get every finite moment for this normalized sum.

Now traverse the row in (F9) starting from a wall endpoint. At each step take a block of $\max(1,\lfloor d/20\rfloor)$ faces with $d$ the wall distance of the first face in that block, truncating the last block as needed. Its weighted sum has $L^p$ norm at most a constant times $1+d$ for weights in $[-1,1]$. The sum of these bounds for all full blocks is $O(m)$, and even in the last one $d\le m+1$ by the endpoint assumption. Minkowski gives (F9).

## 2. A band cut

Retain rows $0$ through $2m$ for $2m$ the largest even integer at most $T$. First suppose both true side columns there have synchronized alternating data as in [ends §1](ends.md) with $e_0=0$. Condition on the end rows and everything outside the band. The conditional law is exactly the transfer law. All complete squares not counted in the band which meet it can use only conditioned sites, by the side requirement. Every face strictly inside it was free. In particular no restriction is imposed by the shape of the outside.

For either end row, let $P$ denote the random starting or ending set of occupied indices. The two sets have the same size $n=W/2+O(1)$ by the side constraints. For all $k\ge1$ we have
$$
     \left\|\sum_{i\in P}\cos(kx_i)\right\|_{L^2}\le C(1+k),
              \qquad x_i=(i-\tfrac12)\pi/W .
$$
For $k\ge W$ this is immediate. Otherwise the constant-density cosine sum vanishes. Use the horizontal increments, summation by parts as in [ends §3](ends.md), and (F9) on the row, including its wall endpoints. The endpoint heights are bounded, and $W|\sin(k\pi/(2W))|\le Ck$.

For any $M\ge1$, except on an event of probability at most $C/M^2$, both rows therefore have all absolute cosine sums at most $M(1+k)^2$, by union bound. This suffices for all uniform bounds on $Q,1/Q$ on compact subsets of the disk, by the logarithmic expansion of [rows §3](rows.md). Consequently (F3) and (F7) hold uniformly over these retained profiles, with constants allowed to depend on $M$. The proof of (E3) uses exactly these bounds, the fixed bandwidth, and the rank estimate. In particular the conditional variance and squared difference of the conditional mean from the starting statistic tend to zero uniformly on this good event, at each fixed frequency and whenever $r/W\to0$. Uniformity follows also by applying that proof to any offending deterministic sequence of good endpoints.

The row sine statistics
$$
       Y_k(r)=W^{-1}\sum_{i=1}^{W-1}h(i,2r)\sin(k\pi i/W)
$$
have uniformly bounded fourth moments unconditionally by (F9). Thus after the conditional comparison on the good event, Cauchy–Schwarz bounds the remaining contribution to the second moment of the difference by $C/M$. Letting $M$ increase and using the conversion in [ends §3](ends.md) gives
$$
       E|Y_k(r)-Y_k(0)|^2\longrightarrow0
                          \quad\text{if }r/W\to0.                  \tag{F10}
$$
This equally holds with the sine replaced by any continuous weight $\phi(i/W)$ supported strictly inside $(0,1)$, by (F9) and uniform approximation by finite sine sums. For example approximate $\phi(x)/\sin(\pi x)$ by a polynomial in $\cos(\pi x)$.

## 3. Trace identification and the comparison walls

Use nonnegative smooth weights supported within the true bottom edge in the statement. Their row-zero statistic is deterministic and tends to the corresponding integral of the weak-* limit. Use a sequence of positive rescaled heights $y\downarrow0$, after taking the mesh limit on interior even rows at each fixed $y$. As in [ends §3](ends.md), (F10) applies to these iterated limits by diagonalization. The mean gives equality of the trace mean with the weak-* limit by nontangential convergence to the wall. For variance keep only pairs inside disjoint closed intervals in the support of a weight strictly positive on them. All discarded covariance terms are nonnegative by FKG. At fixed $y$ the retained contribution tends by (S2) to that for the zero-boundary GFF plus the harmonic part. Drop the nonnegative Green term. As $y\downarrow0$, bounded convergence gives the integrated trace covariance of the two intervals against the weight. It must vanish by (F10). The boundary covariance is nonnegative almost everywhere by [zoom §2](zoom.md), so vanishes almost everywhere on the square of the true edge interval. The trace is deterministic there by testing against a countable dense family, since its diagonal has zero two-dimensional measure.

For arbitrary prescribed data apply the following comparison on the **whole original domain** before conditioning. Choose $j>K+2$ of the parity required at the bottom of the left column and $l\in\{j,j+1\}$ with $l-j\equiv W\bmod2$. On the two side columns of the retained band prescribe $b=j+e_t,l+e_t$ with $e_t=t\bmod2$. These values are 1-Lipschitz in the graph distance $d_G$ on the whole face domain. At every boundary face $v$ take as new upper data
$$
      \max\left(\zeta(v),\ \max_w\{b(w)-d_G(v,w)\}\right)
$$
where $w$ ranges over the two columns. This agrees with $b$ on those columns, has the correct parity, and extends by the graph Lipschitz rule. It changes no original datum more than a bounded number of lattice steps from the columns. For a lower comparison use $-j+e_t,-l+e_t$ and minima with distances added. The column data in both constructions are uniformly bounded and synchronized. Their changes leave the limiting profile on compact subintervals of the target edge unchanged. By the common-domain lattice comparison and then harmonic measure testing, the original limiting harmonic field is stochastically between the two others at each interior point. One can always take common further subsequences for these two limits. Approaching the edge, they both have the same deterministic trace just proved, hence so does the original field.

## 4. Polygons

For a compact interval strictly inside a horizontal edge, take the component of a horizontal slice just inside the polygon meeting its inward continuation. Until the next distinct vertex height, the component is an interval between two vertical edges. In the discrete polygon take the corresponding band with a sufficiently small fixed positive limiting thickness. The bottom horizontal row includes the prescribed interval and may extend past it at a reflex corner. The supporting lines are grid lines between rows and columns, and the first row is taken immediately on the inside. All horizontal edges on the same line were moved together. Thus even when a distant reflex corner is at this same level, the occupied columns are constant from that first row up to the next distinct height. The columns bounding this component have no outside lateral neighbours in the domain, exactly as required.

Reflect or rotate to handle the other edges. A bounded simple polygon has only finitely many vertices and they have harmonic measure zero. On each straight edge away from the vertices the conformal map extends analytically with nonzero derivative, so the trace assertions in length and in harmonic measure agree. The Poisson formula now identifies the entire bounded harmonic part deterministically. This proves the uncentred statement and the centred result along every sequence, since for the latter we may always extract weak-* limits of the bounded profiles from any subsequence.
