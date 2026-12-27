# A local formula for the diagonal trace

Assume [the uniform angle criterion](criterion.md). A boundary window means a consecutive string of actual end heights on the even sites. A law of local windows, possibly varying with the macroscopic position along the end, determines the entire limiting trace there. Thus the angle criterion also gives an **uncentered** convergence theorem when these local statistics converge. We give an operator formula and prove uniform approximability by finite windows. It applies to aperiodic data as well as periodic data. The singular value hypothesis is used throughout.

## 1. Statement

Use $n=W/2$ and let $v_j$ now denote the actual height at end site $2j$, $0\le j\le n$. Extend the word outside by zero for definiteness. Use any weak subsequential limit of
$$
          \frac1n\sum_{j=1}^n \delta_{(j/n,\,(v_{j+l})_{l\in\mathbb Z})}
                             \ \longrightarrow\ dx\,\mu_x(dv).       \tag{D23}
$$
This takes place in the product of $[0,1]$ with the compact space of words on the finite height alphabet. Equivalently test finite windows against continuous functions of the position. The first marginal of the limit is Lebesgue measure. Take the two ends on a common subsequence.

We specify a real function $\Phi$ on the compact set of all bulk word limits, that is, local limits along sequences of indices with $j,n-j\to\infty$. This set supports $\mu_x$ for almost every $x$. To see this, any finite cylinder disjoint from the set can occur only within bounded distance of the ends, by compactness, and there are countably many cylinders.

For $v$ a bulk word, use the whole site line $\mathbb Z$ with pairs $(2j-1,2j)$ for $j\in\mathbb Z$. Let $A$ be the orthogonal projection given on pair $j$ by the span specified by $1+(v_j-v_{j-1})/2$ in [diagonal §1](diagonal.md). Thus the block is zero, the orthogonal projection onto constants, or the identity. Use the infinite swaps and operators $C,J,D$ of [period §1](period.md). Set
$$
 \begin{aligned}
 P&={\bf1}_{(0,\infty)}(C),\qquad R=D^{-1}P D^{-1},\\
 Q&=(A R A+I-A)^{-1} A R,\\
 X_s&=s-\tfrac12,\qquad
 \Delta_s=(-1)^s/2,\qquad
 K=\Delta+[D,X]D^{-1},
 \end{aligned}
$$
where $X,\Delta$ act by multiplication. The commutator is bounded, as shown below. The inverse in $Q$ exists with a uniform norm bound. Define
$$
               \Phi(v)=v_0-\sum_{s=-1,0}(QK)_{ss}.                  \tag{D24}
$$
This is continuous on the bulk word set. Along (D23) the uncentered limit has trace on the given end
$$
                            U(x)=\int\Phi(v)\,\mu_x(dv)              \tag{D25}
$$
almost everywhere. Use zero on the two lateral sides and the corresponding formula on the opposite end. The limiting field is the Dirichlet GFF of [the decomposition](split.md) plus the harmonic extension of these traces.

## 2. Passing to the infinite line

First form the same operators on a finite interval with the plus comparison sign and its actual data. Then $Q$ is exactly the projection $Q_+$ from [currents §3](currents.md). Indeed $P=V_0V_0^t$. On $\operatorname{ran} A$ the quadratic form of $R$ is the squared norm of $V_0^tD^{-1}$. On that space the map has smallest singular value uniformly positive by the hypothesis, since the columns of $E$ are orthogonal with norms in $[1,\sqrt2]$. Thus $ARA+I-A$ is uniformly positive. The resulting $Q$ projects onto $\operatorname{ran} A$ and kills the kernel of $V_0^tD^{-1}$, proving the identification by dimensions.

Translate any bulk sequence of intervals so pair $j$ becomes pair zero. Use zero padding for the finite $C,J,A$ and form the remaining operators by the same formulas. The identity on the padded complement in $ARA+I-A$ keeps its lower bound. Along a local word limit, $C,J,A$ converge strongly to their infinite counterparts by testing finitely supported vectors. The continuous functions $D^{\pm1}$ of $J$ therefore converge strongly. So does $P$, since the whole-line adjacency $C$ has no eigenvalue at zero. Explicitly its Fourier multiplier is $2\cos\theta$. A continuous approximation of the positive indicator only needs an error interval about zero, whose spectral mass for each fixed test vector tends to zero as the interval shrinks, by bounding it by continuous cutoffs and using strong convergence for those cutoffs.

The lower bound on $ARA+I-A$ passes to the limit. The inverse converges strongly by the resolvent identity. To see the same for $K$ observe that $[J,X]$ is bounded with uniformly bounded entries on the nearest-neighbor diagonals, and is unchanged by recentering $X$ by a constant. For $D=\sum_{a\ge0}d_a J^a$ the commutator on finitely supported inputs is therefore given by the norm-convergent series
$$
                 \sum_{a\ge1}d_a\sum_{l=0}^{a-1}
                           J^l [J,X] J^{a-1-l}.
$$
Each term converges strongly under translation, and the norm tails are uniform since the series for $D$ has radius greater than two. This proves convergence of the two relevant diagonal entries of $QK$. Applying the same argument to converging infinite words proves continuity of $\Phi$.

In particular the finite analogues $\Phi_j$ of (D24) converge to $\Phi(v)$ along every such bulk sequence with word limit $v$. They are uniformly bounded. For any $\epsilon>0$ the function $\Phi$ can be approximated uniformly on its compact domain within $\epsilon$ by a bounded function of a finite window, by choosing one representative of each cylinder meeting the domain. Set this function to zero on cylinders not meeting the domain. The finite analogues differ from this window function by at most $2\epsilon$ except within bounded distance of the ends, by the sequential convergence just proved. Consequently the empirical measures weighted by $\Phi_j$ converge along (D23) to the marginal in $x$ weighted by the right side of (D25).

## 3. Recovering the trace

Write $\eta=k\pi/W$ for fixed positive integer $k$ and $B=\operatorname{diag}(\sin(\eta X_s))$ on the finite interval. Let $C_k=\cos(\eta X)$ and $C^\circ$ be the pair-midpoint version in [currents §1](currents.md). In operator norm,
$$
             D C_k D^{-1}= C^\circ-\eta B K + O_k(W^{-2}).          \tag{D26}
$$
Indeed $X_s-\Delta_s$ is the pair midpoint. For the commutator $[D,C_k]$ Taylor expansion of its $(s,t)$ entry gives $-\eta B_{ss}(t-s)D_{st}$ plus an error bounded by $\eta^2(t-s)^2|D_{st}|/2$. This gives the stated operator error by the uniform exponential decay of $D_{st}$ from its power series and the bandwidth of $J$.

By (D13) and its finite trace formula, the limiting integral of $U(x)\sin(k\pi x)$ equals the limit of
$$
                 \frac{2}{k\pi}\operatorname{Tr}(Q D C_k D^{-1}).
$$
Here and below pass to any further subsequence with convergent graph entries and a field limit. The $C^\circ$ term is the trace on the end space. Thus it gives exactly
$$
 \frac{2}{k\pi}\sum_{j=1}^n
    \left(1+\tfrac12(v_j-v_{j-1})\right)\cos((2j-1)\eta)
       =\frac{2\sin\eta}{k\pi}\sum_{j=1}^{n-1}v_j\sin(2j\eta).
$$
For the correction in (D26) one may move $B$ through $K$ at a norm cost $O_k(1/W)$ by the same exponential decay, also valid for $K$. Within pair $j$ replace its diagonal values by $\sin(2j\eta)$ at the same cost. After taking the trace, all discarded terms are $o(1)$ because of the extra factor $\eta$ or the second-order remainder and the uniform bound on $Q$. We obtain
$$
             \frac1n\sum_{j=1}^n\Phi_j\sin(k\pi j/n)+o(1).
$$
By §2 this gives precisely the sine coefficients of (D25). The trace is deterministic by the criterion, and the sine basis is complete. This identifies every subsequential field limit along (D23), proving the claim.
