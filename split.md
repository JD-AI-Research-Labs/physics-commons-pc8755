# The field left over after the Dirichlet part

Use the isotropic six-vertex model in [Averous, Duminil-Copin, He, Lammers and Manolescu](https://arxiv.org/abs/2610.07454), abbreviated A. Fix $\Delta\in I_{\rm CI}$, $a=b=1$, $c\ge1$ and $\sigma^2=2/\arccos\Delta$. Take simply connected discrete domains converging in the Carathéodory sense to a simply connected proper domain $D$. Assume only deterministic admissible boundary heights of absolute value at most $K$, with no bound on the number of changes. Write $G=G_D$ with singular part $-(2\pi)^{-1}\log|x-y|$. Our tests are finite signed Borel measures compactly supported in $D$ of finite Dirichlet energy, i.e. with $\iint G\,d|\varphi|\,d|\varphi|<\infty$. This is the ordinary finite integral convention in A (5) for measures with support in the domain, using compact supports so the tests are eventually defined on the approximations. In particular this covers smooth compactly supported tests and interior circle measures. No prescription outside the discrete domains is needed.

## 1. Statement

Along every sequence there is a subsequence and a random bounded harmonic function $H$ such that the **uncentered** fields converge on every finite family of the above tests, jointly in law and in all moments, to
$$
                        \sigma\Gamma^D+H,                         \tag{S1}
$$
where $\Gamma^D$ is a zero-Dirichlet GFF **independent** of $H$. Here $|H|\le B$ almost surely, with $B$ any fixed even integer at least $K+1$. The same subsequence gives convergence of all the uncentered multipoint functions, uniformly on compact sets off the diagonals. The limit at distinct points $x_1,\ldots,x_k$ is
$$
       \Psi_k(x_1,\ldots,x_k)=\sum_{\pi}
             \prod_{\{i,j\}\in\pi}\sigma^2 G(x_i,x_j)
                    \ E\prod_{l\ {\rm unpaired}} H(x_l).        \tag{S2}
$$
The sum includes every partial pairing, including the empty pairing. For centered heights replace $H$ by $H-EH$. The law of $H$ is unique for given subsequential correlations.

The conclusion leaves open whether $H$ is necessarily deterministic. We do not assume Gaussianity of the residual, a boundary mixing theorem, or convergence of the discrete means along the original sequence.

## 2. Integrability of the lattice observables

By [the even-domain comparison](even.md) and A Theorem 1.4, for each fixed nonnegative test the random variables $\langle h_\delta,\varphi\rangle$ are tight. This extends to signed tests by decomposing the measure. For clarity we prove uniform integrability at every moment order. This will let us work with disjoint supports first, avoiding any uniform estimate of discrete correlations near a multiple collision.

Write the height at each face as $h_i=2v_i+e_i$ with $v_i$ integral and $e_i\in\{0,1\}$ fixed by parity. For any two admissible assignments $v,w$, both coordinatewise rounded midpoints $v^-=\lfloor(v+w)/2\rfloor$ and $v^+=\lceil(v+w)/2\rceil$ are admissible. In fact the oriented neighbor differences in $v$ are constrained to two consecutive integers, and the difference of the rounded averages is a rounding of the average difference. Fixed boundary data are preserved.

At a complete square with cyclic heights $a_1,\ldots,a_4$ the local weight is
$$
          c\exp\left(-\tfrac14\log c
               \left[(a_1-a_3)^2+(a_2-a_4)^2\right]\right).
$$
Indeed at most one diagonal differs, then by two. At each diagonal the two rounded differences in $v$ sum to the original sum of differences and differ by at most one. Since diagonal parities agree, the sum of squares in heights cannot increase. Thus the probability mass $p$ satisfies
$$
                     p(v)p(w)\le p(v^-)p(v^+).                   \tag{S3}
$$

For $Y=\langle h_\delta,\varphi\rangle$ put $M=|\varphi|(D)$. Either midpoint gives $Y$ within $M$ of the arithmetic average. Write $T(s)=\Pr(Y\ge s)$. Apply the discrete midpoint inequality of [Klartag and Lehec, as stated in Gozlan et al., Theorem 3](https://arxiv.org/pdf/1905.04038#page=2) to $p$ restricted in turn to $Y\ge s$, $Y\ge t$, and twice to $Y\ge (s+t)/2-M$. The hypothesis follows from (S3). The one-dimensional inequality tensorizes by summing in the last coordinate with the two other vectors fixed, then inducting. Thus
$$
             T(s)T(t)\le T\big((s+t)/2-M\big)^2 .               \tag{S4}
$$
Choose $b>0$ with $T(-b)\ge3/4$ and $T(b)\le1/4$ uniformly by tightness. For $r_0=b$ and $r_{j+1}=2r_j+b+2M$, (S4) gives $T(r_{j+1})\le(4/3)T(r_j)^2$. Since $r_j\le (2b+2M)2^j$, this gives a uniform exponential upper tail. Apply the same proof to $-Y$. In particular every finite product on fixed tests is uniformly integrable by Hölder's inequality.

## 3. Removing the pair singularities

The interior steps of [A §§10.1–10.4](https://arxiv.org/pdf/2610.07454#page=48) give a common subsequence along which all distinct-point correlations converge locally uniformly to functions $\Psi_k$ harmonic in each point. We use only the parts that precede boundary identification. More precisely, the local bounds follow by conditioning in disjoint neighborhoods using Lemmas 4.2–4.3. Proposition 10.1 yields equicontinuity up to the vanishing mesh error, as in Proposition 10.3 and Remark 10.4. Use a diagonal exhaustion of compact sets and orders. A Theorem 1.3 gives harmonicity by the mean value property on sufficiently small circles. Rescale fixed interior neighborhoods as needed and include a point of the complement in a larger fixed box. The bounds here are for uniformly bounded boundary heights. They do not require the marked boundary arcs in A Theorem 1.4.

The other interior input is part (3) of the proof in [A §10.4](https://arxiv.org/pdf/2610.07454#page=50), from Proposition 10.2. With the other points distinct and fixed,
$$
     \Psi_k(x_1,\ldots,x_k)=
     \sigma^2G(x_1,x_2)\Psi_{k-2}(x_3,\ldots,x_k)+O(1)
                          \quad(x_1\to x_2),                     \tag{S5}
$$
where $\Psi_0=1$. The argument uses a flower around the pair in a fixed interior box disjoint from the other insertions. The bounded oscillation and height moment estimates there use the initial uniform bound, and the merging estimate within the flower is for arbitrary admissible height conditions. Neither the outer arc values nor A Proposition 9.1 enter this step. Using $G_D$ instead of the full-plane logarithm changes only the bounded term.

Define $R_0=1$ and inductively solve (S2) for the term of the empty pairing, replacing $E\prod H$ everywhere by the corresponding $R$ of the unpaired arguments. Thus $R_1=\Psi_1$ and $R_2=\Psi_2-\sigma^2G$. We claim that $R_k$ extends continuously and separately harmonically to **all** of $D^k$. Assuming this for lower orders, fix every point except the first, the fixed points being distinct. Off them $R_k$ is harmonic in the first point. At a collision with the second point the sum of the subtracted terms pairing 1 and 2 is exactly the leading term of (S5), and all other subtracted terms are bounded by induction. Hence every such singularity is removable.

For simultaneous collisions use small disks around the points of a tuple, choosing concentric disks with distinct radii for repeated points and disjoint closed disks for distinct centers. Their boundary circles are pairwise disjoint. In smaller neighborhoods, integrate the values of $R_k$ on the product of those circles against the product of their Poisson kernels. This is continuous and separately harmonic. For distinct interior arguments close enough to the centers it agrees with $R_k$ by applying the single-coordinate assertion one argument at a time. Indeed these arguments can all be taken strictly inside the smallest relevant circle, so the fixed arguments at every step stay distinct. The extensions agree by density.

## 4. Sampling the harmonic part

Fix a countable dense set of points of $D$ and a conformal coordinate $\psi:D\to\mathbb D$. For a point $x$ of this set let $\mu_{x,r}$ be harmonic measure from $x$ on $|\psi|=r$, for rational $|\psi(x)|<r<1$. These are compact finite-energy probability measures, with smooth bounded density on each fixed smooth circle image. Take a further subsequence with a joint law limit $X$ on this countable family. By §2 all mixed moments pass to the limit. We can include any finite number of additional tests by subextraction later.

For any compact finite-energy tests in this representation, the limiting variables satisfy
$$
        \|X(\varphi)\|_p\le C_p\big(B|\varphi|(D)+
                     \sigma\sqrt{G(|\varphi|,|\varphi|)}\big),      \tag{S6}
$$
writing $G(\mu,\nu)$ for the integral against the two measures. Indeed (E2) holds for each nonnegative test by the same comparison and A Theorem 1.4, and bounds its two tails by a Gaussian translated by $\pm B|\varphi|(D)$. Apply this separately to both signs. The bounds also imply moment determinacy of all finite lists.

For tests with disjoint compact supports, Fubini, convergence off the diagonals and §2 identify the mixed moment with the integral of $\Psi_k$. This extends to overlapping supports as follows. Include the restrictions of the tests to all cells of successively finer finite partitions of their common compact support. Choose rectangular grids of vanishing mesh, with grid lines of measure zero for all the total variations. Products with distinct cells obey the disjoint-support formula by first trimming the cells slightly and then removing the trimming. Indeed (S6) makes the contribution of the trimmed-off strips vanish in every $L^p$ by finite energy, and the limiting integrand is absolutely integrable by the pairing expansion with the locally bounded $R_j$. Finite cross energies follow by Cauchy–Schwarz for the positive definite Green kernel.

For repeated cells, use the inclusion-exclusion formula on the equalities of cell indices in the multilinear expansion. Each nonempty intersection of equalities gives groups of indices forced to the same cell, with unrestricted independent summation between groups. Each singleton sums to its original test by linearity. For a group of size $j\ge2$ its sum of products has $L^p$ norm at most
$$
            C_{j,p}\sum_U
            \left[\lambda(U)+\sqrt{G(\lambda|_U,\lambda|_U)}\right]^j,
              \qquad \lambda=\sum_i|\varphi_i|.
$$
Use (S6) and Hölder. This tends to zero already for $j=2$ by finite energy and absence of atoms, applying dominated convergence to pairs lying in the same cell. The higher sums vanish as well. Hölder across the groups now proves the claim. On the integral side repeated cells also contribute a vanishing amount by absolute integrability. This proves the mixed moment formula with $\Psi_k$ for all the tests, allowing repetitions. The extra countably many restrictions can always be included by tightness and subextraction, with linear identities passing to the limit.

In particular for the harmonic measures,
$$
 E[X(\mu_{x,r})X(\mu_{y,s})]
                  = R_2(x,y)+\sigma^2G(\mu_{x,r},\mu_{y,s}).
$$
The last Green term tends to zero as $r,s\uparrow1$. Indeed the self-energy equals $(2\pi)^{-1}\log[(1-|\psi(x)|^2)r/(r^2-|\psi(x)|^2)]$ by subtracting the disk Green function of radius $r$ from that of the unit disk at the pole. Equivalently sweep the pole to the circle by harmonic measure, which preserves the potential outside the circle, and evaluate its harmonic extension at the pole. Use Cauchy–Schwarz for cross terms.

Consequently $X(\mu_{x,r})$ is Cauchy in $L^2$ for each $x$, and converges in every finite $L^p$ by (S6). Write $H(x)$ for its limit. The Gaussian upper and lower bounds with vanishing variance imply $|H(x)|\le B$ almost surely. Applying the mixed moment formula at any list of these points and letting the radii tend to one gives
$$
                    E\prod_{i=1}^k H(x_i)=R_k(x_1,\ldots,x_k).
$$
Indeed all terms with a Green pair tend to zero by the energy bound, since the integrations separate across pairs and the harmonic residual. The latter is evaluated by the Poisson formula.

Extend $H$ to all points by mean-square continuity using $R_2$. This gives a harmonic function with values in $L^2$ of the probability space, since its mean value identities have squared error zero by separate harmonicity of $R_2$. For a pathwise version take a countable cover by relatively compact disks. On each use Poisson extension of the $L^2$ boundary values, which have jointly measurable representatives by mean-square continuity and are bounded by $B$ almost everywhere. The extensions agree almost surely on dense countable sets in the overlaps, hence everywhere. This gives the claimed bounded random harmonic function. The moment identities extend by continuity.

Taking an independent Dirichlet GFF now gives exactly the mixed moments of all the limiting tests by Wick's formula. The Gaussian tails and bounded shift give determinacy. Every further subsequential limit of any finite list thus has this same law. This proves (S1) and (S2), including uniqueness in law of $H$ from the correlation limits.
