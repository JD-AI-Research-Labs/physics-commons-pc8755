# Arbitrary bounded heights on all four diagonal sides

At $a=b=1,c=\sqrt2$, use face centers with the diagonal coordinates of [the transfer](diagonal.md). Intersect the face lattice with a rectangle whose coordinate ranges are integer intervals in these diagonal coordinates. There is **no parity restriction** on either length or on the positions of the sides. Take a sequence converging after rescaling to a nondegenerate rectangle, with deterministic admissible boundary heights bounded by a fixed constant. Then the centered height field converges to the zero-Dirichlet GFF with variance parameter $4/\pi$, with the test, moment and correlation conclusions of [the decomposition](split.md).

## 1. Cutting at most one layer from each of three sides

Consider one chosen side. By rotation or reflection take it to be the bottom. Orient the coordinates $i,t$ so $t=0$ there and $i=0$ at the first face center on this side. Thus $i\equiv t\pmod 2$ and the coordinate ranges are
$$
     -\delta_1\le i\le 2n+\delta_2,\qquad
                   0\le t\le 2m+\delta_3,\qquad
            \delta_1,\delta_2,\delta_3\in\{0,1\}.
$$
Both $n,m$ tend to infinity. After adding a constant zero or one and passing to a subsequence we may take the bottom heights to be even. Let $K$ bound the adjusted data in absolute value. Write $v_j$ for the height at $(2j,0)$, $0\le j\le n$.

Keep just the rectangle $R$ with all three deltas removed from the coordinate ranges. All deleted faces were original boundary faces, and $R$ is connected since edges change both coordinates by one in absolute value. Its new outer lines at $i=0,2n$ and $t=2m$ and the retained bottom form its boundary. Choose an even $M\ge K+2$. For the upper comparison put constant height $M$ on the sides and top of $R$, and put
$$
               v_j^+=\max(v_j,M-2j,M-2(n-j))
$$
on the bottom. For the lower comparison put $-M$ on sides and top and
$$
               v_j^-=\min(v_j,-M+2j,-M+2(n-j)).
$$
The two bottom words agree with the old one except within bounded distance of the corners. The original bottom word changes by at most two per pair step by the path of length two through the next row. Both new words have the same property. The bounds involving the distance to an end give the required Lipschitz bounds against the corresponding lateral height. Against the top use the diverging height of $R$. Thus the data are admissible, by the parity and graph distance criterion.

In the notation of [even §2](even.md), the upper data dominate the old retained boundary values. Every deleted neighbor of a retained site is next to a new outer line, where the comparison value is $M$. On the bottom such a neighbor is possible only at a corner. Thus the comparison value is at least one above the deleted datum whenever needed. The reversed bounds hold for the lower data. This proves the stochastic inequalities
$$
                    h^-\preceq h|_R\preceq h^+                 \tag{Ferm38}
$$
including the cut interactions. In particular we do not identify the conditional interactions after the cut with the ordinary rectangular ones.

## 2. Passing to the trace

Extract a common subsequence with the field limits of [the decomposition](split.md) and with the comparison end traces of [(Ferm37)](bounded.md). The latter apply at opposite lateral levels $\pm M$ since one can choose one common height range. Local agreement on every compact subinterval of the bottom gives the **same deterministic trace** there for the two comparisons. Their actual physical traces agree with those limits by the physical-law step of [two-level §3](two-level.md). The three rectangles converge to the same domain in the common coordinates.

For clarity, fix an interior point and apply (Ferm38) to the nonnegative test given by harmonic measure at this point on the boundary of a compact disk exhaustion in conformal coordinates, with the point sent to zero. This is a fixed finite-energy test at each exhaustion stage and is supported inside $R$ for sufficiently fine meshes. The comparison orders persist in the weak limits. In each limit the harmonic part tested in this way equals its value at the point, while the Gaussian variance tends to zero as the conformal radii tend to one, by the disk Green function. Thus the harmonic values are stochastically ordered. Approach the chosen side in the inward normal direction at common almost-everywhere trace points, using Fubini for the random bounded harmonic functions. The middle trace is squeezed between two copies of the same deterministic value. Hence it is deterministic as a boundary function.

Repeat on all four sides after the same finite collection of extractions and undo the height shifts. Corners have harmonic measure zero. The bounded harmonic part is determined by these traces, so it is deterministic on every such extracted subsequence. Centering therefore leaves precisely the Dirichlet Gaussian field. Since every subsequence admits this extraction, the assertion holds along the full sequence.
