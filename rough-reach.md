# Reaching an arbitrary flat-height boundary

Use an even disk on the corner grid of [shoulders](shoulders.md), with all perimeter heights zero. Its perimeter may take arbitrarily many turns. Distances in this note are in the maximum norm, in cell units. Write $Q(z,r)$ for the closed square. The height sites are corners and centers. Ordinary steps run along spokes.

Consider two such disks, one in each independent sample, having a common interior corner $z$ with common distance $d$ to their perimeter. Assume their local components at $z$ inside $Q(z,8d)$ agree. This means agreement of open connected components, including their perimeter incidences, in the open square. A path beginning at $z$ and staying in a strictly smaller square can access only this shared chart up to its first boundary encounter. Write $D=(h_1-h_2)/2$. There is an event of an ordinary path from $Q(z,d/8)$ to the common perimeter, inside $Q(z,4d)$, at $D\ge-M$. The failure probabilities satisfy
$$
                     \lim_{M\to\infty}\sup \mathbb P(\text{failure})=0
                                                               \tag{Rch1}
$$
uniformly in the allowed disks, $z$ and $d$. We can use paths in the local component except at their terminal corner.

## 1. Two separated places to try

The distance $d$ is integral. Fix a sufficiently large integer $R$ and suppose first $d\ge100R$. Use a coarse square net of spacing $b=\lfloor d/R\rfloor$ with site $z$ at its center. Call a net site admissible if it is in $Q(z,3d)$ and has distance at least $5b$ from the complement of the common local open component. Take the nearest-neighbor component of admissible sites from $z$. Its closed net cells of side $b$ centered at these sites form a union $F$. It contains $Q(z,d-7b)$. It is disjoint from the true perimeter and from the exterior of either disk.

There are two sites $z_1,z_2$ in this component, within distance $2d$ of $z$, with
$$
       |z_1-z_2|_\infty\ge d/4,\qquad
       5b\le d_i\le6b,\qquad d_i=\operatorname{dist}(z_i,\partial D_{\rm geom}),
                                                               \tag{Rch2}
$$
where $D_{\rm geom}$ denotes either disk. To see it, take a nearest perimeter point $x$. It is in the unbounded complement of $F$, since the whole perimeter and the exterior of the simple polygon avoid $F$. Traveling from $x$ towards $z$ first meets the outer boundary of $F$ within $8b$ of $x$. This outer boundary has a walk along cell edges reaching the far side of the square $Q(z,d-7b)$. For instance use the boundary walk of the unbounded face of the finite connected graph of the net cell sides, allowing repeats. Along that walk use one outer cell edge near the first encounter and one on first reaching distance $d/3$ from $x$. The centers of the incident cells in $F$ have the required separation. Their neighbors on the other side of the chosen edges are within $3d$ of $z$ and must fail the clearance condition. This proves (Rch2), since all relevant distances to a boundary here are distances to a real perimeter in the common component. Net paths from $z$ to the two centers can be chosen with at most $C R^2$ steps and clearance at least $4b$ throughout, in $Q(z,3d+b)$.

## 2. Regeneration in local windows

Take at each child an inner radius $12d_i$ and an outer radius $\lfloor d/16\rfloor$. Assume $R$ large enough to have room between the radii. We claim in each disk a simple cycle of $+$ wires through the fixed perimeter and interior edges cuts off a new disk about $z_i$ with the following properties. Its perimeter and interior stay in the outer square. Within the inner square every portion of its perimeter is actual perimeter of the old disk. Thus its component at $z_i$ is unchanged there. The probability of failure is at most $C R^{-\alpha}$.

Indeed prescribe the old perimeter wires in the auxiliary plane of shoulders §1. Apply the full-ring trials there at successive fixed ratios between our two radii. All prescribed wires in a trial buffer are favorable. A full surrounding circuit in one such annulus must meet the real perimeter, which reaches inside the smaller square and also passes outside the larger one. Their union has a simple cycle bounding the complementary region of the two curves containing $z_i$. In detail, subdivide at every shared vertex. The two cycles have at least two common vertices since the real perimeter travels between the two sides of the circuit. Their union is two-vertex-connected and the region containing the center lies inside both cycles. Its face boundary is a simple cycle. Away from the old perimeter the new pieces come from the trial annulus. This proves existence with the claimed probability since the ratio of radii is at least a constant times $R$.

Select the outermost qualifying cycle using just the wires in the original disk. Every qualifying cycle contains the same segment of real perimeter nearest the center. Indeed along a segment from $z_i$ to a nearest boundary point the first contact is on both perimeters, with no possible divergence of the two perimeters within the inner square. Hence the bounding cycle of the outer face of two qualifying cycles is another qualifying cycle, by the same two-connectivity argument. This proves existence of a largest enclosed region and the exterior measurability of its selection as in shoulders §3. Upon revealing it and its exterior we obtain an independent ordinary all-zero law inside. The original boundary arcs it uses carry zero and all other portions have the same height by connectivity. The two windows are disjoint by (Rch2), so we can obtain both new disks independently conditional on their joint exterior.

## 3. Recursion

Use the construction in both samples. With the four cycles present, the two child problems meet the hypotheses of (Rch1), with $d_i$ unchanged, because the local components agree through distance $8d_i$. All perimeter sites reachable by a child success in $Q(z_i,4d_i)$ are on the original common boundary.

We explain the extra bulk connections needed. At each child take an ordinary circuit surrounding $Q(z_i,d_i/8)$ in the annulus from $d_i/5$ to $d_i/3$. It intersects every successful child path. Connect from $Q(z,d/8)$ into $Q(z_i,d_i/10)$ along the net route, so as to hit this circuit. Require every extra connection at the same level $D\ge-M$. Such tests can be imposed by at most $C R^2$ long and transverse crossings in fixed aspect rectangles of scales comparable to $b$, with a positive fraction of $b$ in clearance. For example cover each straight step with rectangles of width $b/20$ extended at the ends, using transverse crossings through overlapping squares and winding once for the circuits. Ordinary crossings meet in the plane. One can use the corner grid first with a unit of slack in the level, filling each step with two spokes, as in [the bulk upper bound](high-crossings.md). Bounded displacements preserve the winding and clearances for large $b$. Each test has distance at most $C R b$ to each perimeter, using the distance to the initial closest point. Thus (HC1) bounds the probability of failure of any of these additional tests by $o_{M\to\infty;R}(1)$, **unconditionally**. Bounded $b$ at fixed $R$ requires only the unit-step bound by the distance to the perimeter.

Let $q_M(d)$ be the supremum of failure probabilities at distance $d$. The conditional independence at the two new windows gives
$$
  q_M(d)\le \left(\max_{d'<d} q_M(d')\right)^2+
                          C R^{-\alpha}+o_{M\to\infty;R}(1).
$$
For $d<100R$ one may go from $z$ to a nearest perimeter corner by a path in the closed square of radius $d$, of length $O(d)$ in spokes. Indeed use horizontal and vertical steps of the corner lattice towards a nearest corner, inserting intervening centers in the square, and stop early on encountering the perimeter. All heights along this path are bounded accordingly. For any $0<\delta<1/2$ first choose $R$ and then $M$ so that the two errors together are below $\delta/2$, and the small-distance failure probabilities are zero. Induction gives $q_M(d)\le\delta$ at all distances. This proves (Rch1).
