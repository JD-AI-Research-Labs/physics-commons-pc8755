# Boundary crossings detected by two copies

Use the half-plane zoom of [the boundary reduction](zoom.md) at a fixed good real point. Draw two independent copies with **identical deterministic boundary data**. Set
$$
      D=(h_1-h_2)/2,\qquad S=(h_1+h_2)/2,\qquad
      M=(U_1-U_2)/2 .
$$
Here $U_i$ denote the independent zoom constants. The limiting field for $D$ is $M+(\sigma/\sqrt2)\Gamma^{\mathbb H}$. The following consequence uses no hypothesis on how fast the original boundary heights vary.

## 1. Paths and signs

Use independent uniforms for complete plaquette diagonals, in addition to the two fields. A **positive** path uses sites with $D>0$ and ordinary steps, and may also cross the diagonal of a complete plaquette when its uniform is below $1-c^{-2}$. Equivalently, one can also allow the diagonal when at least one of the intervening corners is positive, since then it can be bypassed. The direct marked steps are the convention for geometric events below. The events of positive connections are increasing in $h_1,-h_2$ and in reversed uniform coordinates.

Conditional on $S,|D|$, signs on nonzero sites must agree on every ordinary edge between them. Conversely all these assignments satisfy all edge constraints, since on an ordinary edge either $S$ or $D$ changes by one and the other is constant. The same applies to the fixed data since $D$ vanishes there. The diagonal weight of the two fields combined is proportional to
$$
       \exp\left(-\tfrac12\log c
                \left[(S_i-S_j)^2+(D_i-D_j)^2\right]\right).
$$
A diagonal linking different ordinary nonzero components must have magnitudes one at both ends, with zeros at the intervening sites. Its weight pays a factor $c^{-2}$ for disagreement. Thus retain the nonzero diagonals with agreeing signs and successful uniforms. Conditional on $S,|D|$ and the resulting retained graph (not the uniforms), signs on its components, with all nonzero ordinary bonds included, are independent fair coins. This follows by expanding the factor as $c^{-2}+(1-c^{-2})1_{\rm agree}$. Redundant bonds inside ordinary components do not affect the statement.

## 2. Chart conventions and a negative cap

Use the conformal maps of the discrete domains to the half-plane, normalized to converge to the chosen map, followed by the same translation and dilation as for the continuum zoom. Draw ordinary edges and the allowed diagonals between face centers before mapping. Take the mesh limit for fixed zoom first. One may throughout use a sufficiently slow diagonal sequence for the countably many tests and tolerances below.

On fixed compact subsets of the half-plane all conformal distortions are controlled after one physical similarity depending on the zoom. Indeed normalize the inverse map at $i$ and use interior distortion and kernel convergence. All mapped edges, **including near the wall**, have vanishing spherical diameter as the mesh tends to zero at fixed zoom. Here is a justification. Work in a disk chart normalized at an interior point. If an edge approaches a compact subset of the limiting domain the claim follows locally. Otherwise any offending images must lie in an annular neighbourhood of the unit circle of width tending to zero, by inverse kernel convergence. A connected set there of fixed positive diameter is hit by Brownian motion from zero with probability bounded below. For instance, start by reaching a small ball on the middle radius of its angular projection, and then leave through the middle sector while staying in that sector and the outer half of the disk. A crossing of the intervening angular strip is unavoidable. More precisely choose a subarc of the image joining the two sides of the sector and staying in it, which separates the inner part from the outer exit. In physical coordinates the corresponding hitting probability tends to zero. For bounded locations away from the pole, stop on a large fixed circle and use the small-disk logarithmic hitting estimate. Escape before killing is uniformly small as the circle grows, by Beurling's estimate using the connected complement at bounded distance; this also handles locations tending to infinity. This proves the claim. In a bounded rectangle we may consequently use strip margins and path fragments between specified vertical lines without a lattice convention at the marks.

Given $a<d$ and $\epsilon>0$ fixed, a **negative cap** is an ordinary path with $D\le-1$ crossing the box
$$
               [a,d]\times[\epsilon/3,2\epsilon/3]
$$
horizontally (take a fragment). It blocks any positive path traveling from below to above in this box. A diagonal of a plaquette can meet an ordinary step only at a common endpoint. We will condition on all the heights outside a sufficiently large half-disk containing the box with margins, writing $\mathcal O$ for these data. The conditional probability $q$ of a negative cap is bounded away from zero in probability, in the precise sense
$$
                 \lim_{b\downarrow0}\limsup P(q<b)=0.            \tag{B1}
$$

To see this, cover a horizontal route in the middle of the cap in physical coordinates by a bounded chain of overlapping squares with proportional spare room. The number and their relative geometry can be taken uniform over the zooms by the distortion observation above. In each one use the ordinary crossing events of [the bulk lemma](replica.md) with a buffer, chaining horizontal and transverse crossings in actual overlap regions. The conditional joint law given $\mathcal O$ has positive association in the stated orders by the height lattice condition, even if the remaining set is irregular. Thus it suffices to show (B1) for each required crossing. For this single test reveal independent thickened flowers outside its buffer, leaving the requisite fixed neighbourhood on the inside. In the unconditional law their boundary oscillations are tight by Lemma 3.9 of [the convergence preprint](https://arxiv.org/pdf/2610.07454). The absolute boundary levels are also tight. Indeed a compact smooth probability average inside the buffered patch has bounded second moment by [the zoom](zoom.md), and its conditional expectation is between the boundary extrema by Lemma 4.2 there. One can use finitely many fixed test patches in chart coordinates to locate such a test inside any of the flowers, by the uniform distortion bounds. Conditional on the exploration and exterior, apply the bulk lemma on the good outcomes. Making their unconditional probability arbitrarily close to one and using conditional Markov for the bad outcomes gives (B1). This reasoning does not condition the original zoom statement on a rare boundary assignment.

## 3. Recovering a sign connection from the trace

Let $A,J$ be two nonempty disjoint bounded open boundary intervals. In each choose a smooth nonnegative probability density of the horizontal coordinate supported strictly inside the interval. Multiply it by a smooth nonnegative probability density supported at heights $s$ to $2s$, obtained by rescaling a fixed density. Denote the corresponding lattice averages of $D$ by $Y_A,Y_J$, taking $s$ to zero sufficiently slowly after the zoom limits. More precisely fix $s$ first, apply the test convergence in the zoom, and diagonalize as $s\downarrow0$. One may use the limiting inverse chart for each fixed zoom and test, since its physical support maps into the desired patch with arbitrarily small error. Both averages have common limiting random part $M$ in the following sense:
$$
         Y_J\Rightarrow M,\qquad E(Y_A-Y_J)^2\longrightarrow0.      \tag{B2}
$$
This follows because the Green self-energies tend to zero. The half-plane kernel at horizontal separation $x$ is bounded above by a constant times $\log(1+16s^2/x^2)$, integrable with integral $O(s)$.

Write $Y_A=\sum_C\sigma_C a_C$, $Y_J=\sum_C\sigma_C b_C$ with the component signs of §1 and nonnegative coefficients obtained by integrating $|D|$. Then
$$
 E\left(\sum_{C:b_C=0}\sigma_C a_C\right)^2
            \le E\sum_C(a_C-b_C)^2=E(Y_A-Y_J)^2 .
$$
Thus except for probability tending to zero, on $Y_J>\theta$ for any fixed $\theta>0$ there is a positive path between the two patches. Indeed $Y_A>\theta/2$ with negligible exceptions, and without such a path all contributions from components with $b_C>0$ are nonpositive. This is a joint conclusion under the two original copies, before any conditioning.

## 4. A thin positive crossing

Suppose $P(M>0)>0$. Fix any interval $(u,v)$ with $u>0$ and $P(u<M<v)>0$, with endpoints of zero probability. Choose disjoint strips above two boundary intervals $[l_1,r_1],[l_2,r_2]$ in this order with a nonempty gap. For a fixed $\epsilon>0$ let $G_i$ be failure of a positive crossing of
$$
                    [l_i,r_i]\times(0,\epsilon)
$$
from its left vertical side to its right vertical side. Extend slightly beyond the two intervals in the horizontal direction to form $[a,d]$. Put $A$ strictly in the gap and $J$ far outside the half-disk of §2 on the right, and use (B2) with the exterior event $E=\{u<Y_J<v\}\in\mathcal O$.

Given the negative cap, a positive path from the patch over $A$ to the one over $J$ must first exit to the left or right below the top of the cap. This forces at least one of the two strip crossings. Therefore, writing $p_i=P(G_i\mid\mathcal O)$, conditional positive association of all three decreasing events and §3 give
$$
             E[1_E p_1p_2q]\le
             P(E\cap G_1\cap G_2\cap\{\text{negative cap}\})
                          \longrightarrow0 .
$$
Here and below expectation is denoted by $E[\cdot]$ as distinct from the event $E$. By (B1), the same holds without $q$, so $E[1_E\min(p_1,p_2)]\to0$.

In particular on a subsequence one fixed strip, say the first, has
$$
      P(W)\ge p_0>0,\qquad P(W\cap G_1)=o(1),\qquad
      W=E\cap\{p_1\le p_2\}\ \in\mathcal O .                         \tag{B3}
$$
Use the other strict comparison if needed. The lower bound can be taken as a quarter of $P(u<M<v)$. We can let $\epsilon$ tend to zero by diagonalization, keeping the same exterior half-disk. In this case the selected exterior event can vary with the index and the probability bound remains unchanged. This works for strips of any fixed finite width. In particular for every such width a chosen strip crossing can hold with asymptotic certainty under an exterior condition of nonvanishing probability, selecting a strictly positive trace difference. No conditional independence of the thinning events or of the two crossings was used.
