# Local bounds for the harmonic trace with arbitrary remote data

This uses [the cut comparison](even.md), [the subsequential decomposition](split.md) and [Averous et al., Theorem 1.4](https://arxiv.org/pdf/2610.07454). Write $f_\delta:G_\delta\to\mathbb D$ and $f:D\to\mathbb D$ for disk maps normalized at the same interior root with positive derivative. Label each exposed side of $G_\delta$ by the image under $f_\delta$ of its midpoint, with height equal to the datum of its incident face. The boundary is read with prime ends throughout.

Say an open arc has bounds $[l,u]$ for integers $l\le u$ if on each of its compact subarcs all labels eventually carry boundary heights in that interval. Let $U$ be the union of the arcs with $l=u$. On $U$ those heights define a locally constant function $a$. Write $H_v$ for the Poisson extension of circle data $v$ pulled back by $f$.

* In every subsequential limit (S1) the bounded harmonic field $H$ has trace in $[l,u]$ on every arc with these bounds, almost surely and at almost every angle. In particular its trace on $U$ is deterministic. The law of the trace at almost every angle of an arc with bounds $[j,j+1]$ has variance at most $1/4$ regardless of oscillations on the mesh scale.
* If the complement of $U$ has length zero, the uncentred limit is
  $$
  \sigma\Gamma^D+H_a,
  $$
  and in particular the centred limit is $\sigma\Gamma^D$. The assertions include joint convergence on compactly supported finite-energy test measures in the domain and multipoint convergence on interior compacts off the diagonals.

There is no bound on the number of boundary changes or a required rate for shrinking exceptional neighbourhoods. For example arbitrary bounded oscillations can be concentrated near a closed set of prime ends of length zero, with countably many different intervening intervals of constancy. The hypothesis on $U$ may also hold only after passage from every subsequence to a further subsequence, with varying $a$, for the conclusion about the centred field.

## 1. Angles survive a single boundary deletion

Delete any subset of the boundary faces and take the component $H_\delta$ at the root, as in [§1](even.md). The same proof gives $H_\delta\to D$. Write $g_\delta$ for its normalized disk map. For each boundary side of $H_\delta$ attach a label on the original circle by the following rule.

1. An old side retains its original label.
2. For each deleted face choose any one of its exposed sides in the original domain. A new side receives the label of the side chosen for the deleted face across it.

For all sides and all their points the labels differ by $o(1)$ from the new disk coordinates under $g_\delta$, uniformly over the deletions.

Here is a useful elementary observation. Any connected path of a bounded number of lattice steps in $G_\delta$ meeting the old wall has $f_\delta$-image of diameter $o(1)$ provided it can be approached within the same local component from the interior. This includes paths across face interiors and closures of sides from their specified bank. Indeed about a wall point take circles of radii from $C\delta$ to $\sqrt\delta$, the first large enough to contain the path with room to spare. For the total length $L(t)$ of the images of their arcs in $G_\delta$,
$$
\int_{C\delta}^{\sqrt\delta} L(t)^2\,\frac{dt}{t}
\le 2\pi\int_{G_\delta}|f_\delta'|^2\,dA=2\pi^2.
$$
Some generic such circle has $L(t)=o(1)$, uniformly. It meets the exterior since the exterior is connected. Its arcs are crosscuts, and any interior point of the path is separated from the root by at least one of them. Indeed finitely many disjoint crosscuts split a disk into components with a tree of adjacencies. The path stays on the nonroot side of that crosscut. The image of this side lies in the small cap of diameter $O(L(t))$ cut off from $0$. The conclusion extends to endpoints by continuity on the chosen bank. In particular different choices of exposed side of one face give labels within $o(1)$, and each new side has $f_\delta$-image within $o(1)$ of its assigned label.

Set $p_\delta=f_\delta\circ g_\delta^{-1}$. On the circle these maps approach the identity in normalized $L^2$, since the squared distance is at most $2-2p_\delta'(0)\to0$ by the first Fourier coefficient and kernel convergence. Regard the labels as step functions on this same circle, constant on each side in the new chart. Thus these functions also approach the identity in $L^2$.

The labels are in cyclic order for every triple with distinct labels. In fact each new side midpoint has access to its labelled old midpoint by a path in the deleted face, disjoint for different deleted faces. An old side midpoint already sits on the old wall. Join the new chart origin to the chosen side midpoints by three radial arcs in that chart. Appending the accesses gives three disjoint arms apart from their common start, so the order agrees in the two charts.

This improves the convergence of labels to uniform convergence. For any small fixed angular mesh choose points with distinct labels within one tenth of the mesh of each prescribed mesh point, both in argument and label, by $L^2$ convergence. The mesh can be regular with at least eight points. Every intervening label lies between the adjacent chosen labels by circular order. In case of equality with some other chosen label, use the two adjacent endpoints and the intervening point as the triple to exclude it. Hence the supremum distance is $O(\text{mesh})$ in the limit. This proves the claim, including one-sided limits at corners.

## 2. Finite comparison profiles

Take a piecewise constant integer function $b$ on the circle with finitely many distinct jumps, each of size one. Assign endpoint values by the right-hand convention. Suppose for all small meshes every original side carries a height at most $b$ at its label. There is an upper comparison with limiting field $\sigma\Gamma^D+H_b$.

Delete each original boundary face whose parity differs from $b$ at **at least one** of its side labels. On such a face choose a side witnessing that mismatch in the rule of §1. On each side of the resulting root component prescribe the value $b$ at its assigned label from §1. The parity is correct at an old side by retention and at a new side by adjacency to a deletion. Every face has well-defined data. Indeed its incident labels are $o(1)$ apart by the short-path observation, and across a single jump distinct values would require opposite parities. The same argument applies to faces joined by a bounded number of lattice steps when testing compatibility. If their data differ by more than one, their graph distance in the component tends uniformly to infinity. Thus the data are 1-Lipschitz in graph distance and extend to admissible heights by the minimum over boundary sites of datum plus graph distance, which has the correct parity.

In cyclic order each profile interval occurs as a single arc of sides and the switch locations converge in the new chart to the given jump points. Indeed each interval has labels strictly inside it by §1. Choose at least three distinct anchors, adding extra ones strictly inside the intervals as needed. The triple order there gives ordinary nondecreasing order on the open circular interval between consecutive distinct labels chosen as anchors, by comparing any two different intervening labels with a third anchor outside. Equal labels cannot split a switch because of the endpoint convention. The uniform angular estimate of §1 thus gives convergence of marked boundary corners, exactly as required for the comparison domains.

The upper comparison in [§2](even.md) applies because at each deleted face the parity mismatch forces the old value to be at least one below $b$ at that label. [Theorem 1.4](https://arxiv.org/pdf/2610.07454) now gives the claimed limiting upper comparison. Reversing the heights supplies the corresponding lower comparison.

## 3. The trace

Pass to any subsequence with the conclusions (S1) and (S2) in [the decomposition](split.md). For a nonnegative test compactly supported in $D$, the comparison in §2 and the closedness of stochastic order give
$$
\langle \sigma\Gamma^D+H,\varphi\rangle
   \ \preceq\ \langle \sigma\Gamma^D+H_b,\varphi\rangle
$$
in law. Use the harmonic measure tests $\mu_{x,r}$ of that decomposition in the coordinate $f$. As $r\uparrow1$ the Gaussian variances tend to zero on both sides, and each harmonic part evaluates exactly at $x$. Therefore $H(x)\le H_b(x)$ almost surely, simultaneously at all points by a countable dense set and continuity. In particular the bounded harmonic field has radial trace at most $b$ almost everywhere, by the Fatou theorem. The lower bound works in precisely the same way.

Given a closed subarc strictly within an arc of bounds $[l,u]$, set $b=u$ on the subarc and raise it to a fixed integer $M>\max(K,|l|,|u|)$ on both sides by finitely many unit jumps in disjoint buffers compactly inside the given open arc. Set $b=M$ elsewhere. This is a valid upper comparison for all sufficiently small meshes. Decrease from $l$ to $-M$ similarly for a lower comparison. Thus the trace on the closed subarc lies in $[l,u]$ almost everywhere. Taking only rational subarcs and integer bounds gives one full probability event for all these conclusions. The variance statement follows by Fubini and the deterministic bound about the midpoint of the interval.

When $U$ has full length the Poisson formula for bounded harmonic functions forces $H=H_a$ almost surely. This identifies every subsequential limit, both on tests and for the off-diagonal functions by (S2). For $x$ tending in the disk chart to any interior angle of a constant arc, $H(x)\to a$ uniformly over all the possible bounded traces with the given bounds there, by the Poisson kernel. The fixed Green pairings involving $x$ vanish. Thus even if $U$ is smaller, all centred multipoint correlations in the limit vanish upon this approach to a constant arc, with the other insertions held fixed and distinct.
