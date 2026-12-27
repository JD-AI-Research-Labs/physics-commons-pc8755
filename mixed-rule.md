# Reading a mixed trace from local words

In [the mixed model](mixed-final.md), group the symbols into letters
$$
           v_j=(v_{2j-1}^\circ,v_{2j}^\circ),\qquad 1\le j\le n,
$$
where $v_s^\circ$ is the prescribed height or a missing-value symbol. One shift now moves by **two steps**. Keep the distinction between an interpolated height and a prescribed one. Take the spatially marked empirical limit $dx\,\mu_x$ of these words as in (D23), disregarding truncated windows at the corners.

The following rule uses the plus sign. In (Mix4) use the statistic
$$
             F_j=\tfrac12(h_{2j-1}+h_{2j})
                     -\sum_{y=2j-1}^{2j}(QK)_{yy},                \tag{Mix7}
$$
where $h$ interpolates missing heights and $\Delta$ in $K$ uses the **actual cells**. A two-step cell may cross a letter boundary. Replacing the two spatial sine weights by the common one at $j/n$ costs $o(1)$ by (Pin1). Thus this statistic gives the limiting trace against sine polynomials.

For a fixed height bound there is a continuous function $\Phi_{\rm mix}$ of the two-sided letters such that
$$
     U(x)=\int\Phi_{\rm mix}\,d\mu_x,\qquad
     \sup_{v=w\ \mathrm{on}\ [-s,s]}
                |\Phi_{\rm mix}(v)-\Phi_{\rm mix}(w)|\le C/(1+s).
$$
Use the triangular construction (Ferm49) in [the continuous rule](continuous.md) with (Mix7) on the auxiliary wall. Keep the $6r+1$ letters, truncate to the outermost marks in that window, interpolate by unit steps in each direction until reaching a nearby even site at height zero, and continue by the usual flat even wall. The interpolation is possible within bounded distance by parity and the height bound. A fixed deterministic choice suffices.

Here are the changes needed in that proof. At fixed $r$ the auxiliary wall differs from the flat matrix in finitely many columns, with the same total particle count on the changed segment between flat marks. The fixed-size determinant of the update stays bounded away from zero by [mixed §1](mixed.md) with constants depending on $r$. Consequently [windows §2](windows.md) gives the same unique bulk limit of its local entries, since the base matrix is still the ordinary flat one and translations preserve step parity. In the middle $2r$ letters of a common window of $6r+1$ letters the sum of absolute differences of (Mix7) remains $O(1)$ by (Pin5) times the exponential kernel tails, exactly as in [windows §4](windows.md). Discarding at most one step at each outer edge to reach a mark costs at most a bounded number of extra positions at the ends of the middle third. These facts give (Ferm49) and the displayed result by the same telescoping and shift invariance. Thus empirical convergence on each side gives uncentered convergence. For four mixed sides the corner adjustments in [mixed final §4](mixed-final.md) preserve the empirical limits.

For two stationary letter laws with a stationary coupling and single-letter mismatch probability $\epsilon$, the difference of the mean traces is at most $C\epsilon\log(e/\epsilon)$ as in (Ferm50), with value zero at zero. If the marks coincide in the coupling and all prescribed heights are ordered, the larger law has strictly larger mean trace whenever $\epsilon>0$. Indeed the ordered block approximation of [the continuous rule §2](continuous.md) still works. In forming each block trim to its first and last common marks and connect to common flat zeros by bounded stretches with all vertices marked. From a pair of ordered starting heights take simultaneous unit steps towards zero, continuing with $0,1,0,1,\dots$ upon reaching zero. This preserves order at every parity, and both are zero at a common even site after boundedly many steps. Reverse the construction on the other side. The joint periodic approximation therefore has equal lateral levels and identical markings in the two finite words. The normalized sum of ordered height gains over the marked sites has positive liminf since each distinct letter contributes at least two. The global strict comparison following (Pin3), with (Mix1) at frequency one, gives a positive difference for the constant limiting traces.
