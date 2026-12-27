# A single continuous rule for a diagonal wall

Work at the free-fermion point. On two-sided words of even heights with steps at most two and any fixed height bound there is a **continuous function** $\Phi$ with
$$
 U(x)=\int\Phi(v)\,\mu_x(dv),\qquad
 \sup_{v=w\ \mathrm{on}\ [-s,s]}|\Phi(v)-\Phi(w)|\le C/(1+s).
                                                               \tag{Ferm48}
$$
Here $dx\,\mu_x$ is any limit of the empirical laws (D23). The function is given below by a uniformly convergent series, without taking a limit of the input words themselves. No spectral angle bound is needed. The rule describes averages and need not equal a pointwise infinite inverse from [the uniform angle case](local.md).

In particular for [diagonal rectangles with four arbitrary bounded sides](all-sides.md), convergence of those local laws on every side suffices for **uncentered** convergence. Choose the respective inward coordinates and shift the heights to be even, fixing the parity by subsequences if necessary. After undoing any height shifts, the limiting field is the Dirichlet Gaussian free field of variance parameter $4/\pi$ plus the deterministic harmonic extension of the traces in (Ferm48). If parity shifts are needed along different subsequences this gives a common limit whenever the resulting absolute traces agree. Indeed the upper and lower comparisons there differ from each original side only at boundedly many sites at its ends, so their empirical laws agree with its own.

## 1. A series with a uniform tail

Let $(\tau v)_j=v_{j+1}$. On the word $v$ keep sites $-3r,\ldots,3r$, attach ramps to zero and take the bulk limit at fixed $r$ in [windows §§2–4](windows.md). Use the same statistic $F_{\infty,j}$ there. Replace the uniform average by the triangular average
$$
     A_r(v)=\sum_j t_r(j)F_{\infty,j},\qquad
     t_r(j)=\frac{(r-|j|)_+}{r^2}.
$$
The sum is taken on this auxiliary word in the bulk limit. The limit exists by fixed-window convergence and the uniform exponential tail of the kernel weighted by (Poly1). Thus $A_r$ is a bounded function of just $6r+1$ letters. For any one of these words the approximating statistic can be computed using integrals from the flat matrix and the finite update in [windows §2](windows.md).

Set
$$
       T_r A(v)=\tfrac14 A(\tau^{-r}v)+\tfrac12 A(v)
                                      +\tfrac14 A(\tau^r v).
$$
We have
$$
                    \|A_{2r}-T_r A_r\|_\infty\le C/r .           \tag{Ferm49}
$$
Indeed $t_{2r}$ equals the same three-shift average of $t_r$ by piecewise linear interpolation. First use the larger auxiliary word for all three small averages. This gives exact equality. For each small average the large word and its own auxiliary word agree throughout the corresponding $6r$ pairs. At the same finite width, the sum of absolute differences of $F_{\infty,j}$ on the central $2r$ pairs is at most a constant by [windows §4](windows.md). The maximum weight there is $1/r$. Pass to the common bulk limit and absorb the bounded small values of $r$ into the constant.

Define
$$
       \Phi=A_1+\sum_{r=1,2,4,\dots}(A_{2r}-T_r A_r).
$$
This series converges uniformly by (Ferm49). The term at scale $r$ uses only $[-6r,6r]$. Summing the tail proves the variation bound of (Ferm48). For any shift-invariant probability $\mu$ the mean of the partial sum ending at $r$ equals $\int A_{2r}\,d\mu$ by telescoping. Almost every $\mu_x$ is shift invariant, by translating each cylinder in (D23) by one index and testing against a continuous function of $x$. Finally the proof of (Ferm46) and its uniform version in §4 apply to $A_r$ since the weights sum to one and have maximum $1/r$. Taking dyadic $r$ to infinity proves the trace identity in (Ferm48).

## 2. Stability in terms of changed sites

Write $\mathcal H(\mu)=\int\Phi\,d\mu$. For two shift-invariant word laws with any shift-invariant coupling, let $\epsilon$ be the probability of a disagreement at site zero. Then
$$
       |\mathcal H(\mu)-\mathcal H(\nu)|
                   \le C\epsilon(1+|\log\epsilon|) .             \tag{Ferm50}
$$
At zero the right hand side is interpreted as zero. In fact the probability of any disagreement in $[-6r,6r]$ is at most $\min(1,(12r+1)\epsilon)$. Multiply by twice the bound in (Ferm49) and sum over dyadic scales, including the initial term separately.

If the coupling is ordered, the larger law has **strictly** larger mean effective height whenever $\epsilon>0$. To see this, approximate the joint law by single periodic ordered pairs. For each length $m$ approximate the probabilities of the finitely many ordered block pairs in total variation by rational frequencies. Concatenate a corresponding multiset of block pairs in any order, with a fixed number of sites for ramps to a common zero and back at every join. These can be taken ordered by moving each height toward zero at speed two and waiting there. For each fixed window size the fraction of terms disturbed by the ramps or block endpoints tends to zero as $m$ increases. Stationarity identifies the limit of all other window frequencies. Repeat each period many times with a cut at a common zero to make two finite ends, so that each limiting local law is spatially constant. Their limiting mean height difference is at least $2\epsilon$ by the even lattice. Apply [strict comparison (Ferm37)](bounded.md) and (Ferm48) to these ends.
