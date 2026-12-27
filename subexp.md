# Arbitrary bounded diagonal ends give subexponential coordinates

Keep [the diagonal rectangles](diagonal.md) at the free-fermion point. The lateral heights are zero. On the two even ends allow **any** admissible deterministic heights bounded by a fixed constant. We do not assume the [angle criterion](criterion.md). In this note we use both signs $e$ separately, taking $W$ even and $n=W/2$.

For an end $P$ with column matrix $E_P$, its graph
$$
     Z(P)=(V_1^t D^{-1} E_P)(V_0^tD^{-1}E_P)^{-1}
$$
exists. Label the leading columns by $1-b$ and trailing rows by $a$, $a,b=1,\ldots,n$ in the shifted indexing of [the current calculation](currents.md). For subsets $A,B\subset[1,n]$ of equal size set
$$
       z_{A,B}(P)=\det [Z(P)_{a,1-b}]_{a\in A,b\in B},\qquad
       E(A,B)=\sum_{a\in A}(a-1/2)+\sum_{b\in B}(b-1/2).
$$
Use increasing $a,b$ and include the empty determinant one. We prove that for **every** $\epsilon>0$
$$
    \sup_{W,P}\sum_{A,B} e^{-\epsilon E(A,B)}
                            |z_{A,B}(P)|^2 <\infty .           \tag{Ferm1}
$$
In particular all fixed graph entries stay bounded, and the graphs damped at positive macroscopic times converge in absolute entry sum on any subsequence with convergent individual entries. This result is independent of any lower bound on the overlap between *different* ends.

## 1. Normalized partition sums

Write $\gamma_a=2\operatorname{arsinh}(\sin((a-1/2)\pi/W))$ and
$$
                  G_{A,B}=\sum_{a\in A}\gamma_a+\sum_{b\in B}\gamma_b .
$$
There are numerical constants $c_1,c_2>0$ with
$$
                c_1 E(A,B)\le W G_{A,B}\le c_2 E(A,B).
$$
Write $G(P)=\det(V_0^tD^{-1}E_P)$, with the common sign of the leading basis chosen so $G(P)>0$. Indeed the $n$th exterior power of $AB$ in (D1) has nonnegative entries and is primitive. It allows each single adjacent particle-hole swap, since the appropriate half-step can make that swap while the other moves are identities. All states have positive holding weight. Hence its leading left eigenvector, the leading minor row of $V^tD^{-1}$, has strictly same-sign entries by Perron–Frobenius. The end minors are nonnegative and not all zero. If the original basis has negative common sign one may equivalently use absolute values for $G(P)$ throughout, without changing any graph.

For $u\ge0$ define
$$
       H_u(P,Q)=\sum_{A,B}z_{A,B}(P)z_{A,B}(Q)e^{-uG_{A,B}}.    \tag{Ferm2}
$$
For $u=m-1/2$, $m$ a positive integer, it equals the physical partition sum of the modified transfer (D1), divided by
$$
                    G(P)G(Q)\Big(\prod_{j=1}^n\lambda_j\Big)^u .
$$
Indeed expand the determinant with end bases against the full matrix $D^{-1}V\Lambda^u V^t D^{-1}$. A term obtained by moving occupied leading indices $1-b$ to $a$ has ratio of minors equal to the displayed graph minor up to a common order sign for the two ends. This proves (Ferm2).

At these physical times the original sum is log-supermodular jointly in the two ordered height profiles. To see the precise input needed, for $P\le P'$ and $Q\le Q'$ restrict the bottom choice to $\{P,P'\}$ and the top to $\{Q,Q'\}$. The allowed configurations still form a sublattice and have the same log-supermodular weights by [the lattice condition](even.md), including the extra one-site factors. Association of the two larger-end events gives the cross product inequality, also valid after normalization. For $u$ at least a fixed positive multiple of $W$ and $W$ sufficiently large all these pairs are feasible by the graph distance criterion.

## 2. Two extremal profiles

Take a fixed integer $s$ so that
$$
        P^\pm_{2j}=\pm2\min(j,s,n-j),\qquad 0\le j\le n,
$$
bracket all the profiles in question. Take $n>2s$. For these two profiles and the flat profile $O$ we first show
$$
                   |Z_{a,1-b}|\le C_s(1+a+b)^{C_s}.             \tag{Ferm3}
$$
We use notation from [pulse §§1–2](pulse.md). The flat calculation there gives this immediately for either sign, since the graph is supported at $a=b$ with absolute ratio $|A(\pi-\theta)/A(\theta)|$ at the corresponding leading angle $\theta$. Use site reversal and interchange the signs of reflection to reduce the nonflat cases to $P^+$, as in [six §3](six.md).

In $P^+$ the first $s$ pairs are full and the last $s$ empty. Relative to the flat matrix replace $s_{n+1-j}$ by $b_j=e_{2j}-e_{2j-1}$ for $1\le j\le s$. This is a choice of basis of the end space. Set
$$
       \delta=(1-e)/2,\qquad
       f_j(y)=\begin{cases}
           \cos((j-1/2)y),&\delta=0,\\
           \sin((j-1/2)y),&\delta=1 .
       \end{cases}
$$
For $B_0=V_0^tD^{-1}E_O$ and $H=B_0^{-1}V_0^tD^{-1}$ the reduced update matrix has entries $R_{ij}=(H b_j)_{n+1-i}$. Up to a common sign and row and column signs it is
$$
        R_{ij}\ \sim\
        \frac2n\sum_{\ell=1}^n(-1)^{\ell-1}
                     w_0(y_\ell) f_i(y_\ell) f_j(y_\ell),       \tag{Ferm4}
$$
where $\sim$ here denotes exactly those sign changes, $y_\ell=(\ell-1/2)\pi/n$ and $w_0(y)=w((\pi-y)/2)$. The sign on row $i$ may be taken as $(-1)^{n-i}$ and on column $j$ as $(-1)^{j-1}$. Indeed for the plus sign the cosine on pair $n+1-i$ becomes a sine at $(n-i+1/2)y_\ell$, up to the row sign. The result is $(-1)^{\ell-1} f_i(y_\ell)$. For the minus sign the sine becomes the corresponding cosine at $(n-i+1/2)y_\ell$ and again gives $(-1)^{\ell-1} f_i(y_\ell)$. The evaluation on $b_j$ supplies $f_j$ with the column sign and the overall sign, by the two formulas in [pulse §1](pulse.md) and [six §1](six.md).

Take fixed real linear combinations of the $f_j$ on both sides to obtain functions $g_j$ with first nonzero Taylor term $y^{r_j}$, where $r_j=\delta+2(j-1)$. This change of basis is invertible by the Vandermonde matrix in $(j-1/2)^2$. After the signs and these combinations, multiply row $i$ by $n^{r_i}$ and column $j$ by $n^{r_j}$. Multiplying also by $n$, the limit of (Ferm4) is the nonsingular matrix
$$
                     w_*\,(\pi/2)^{r_i+r_j}
                         \operatorname{sech}^{(r_i+r_j)}(0).     \tag{Ferm5}
$$
Here the superscript means a derivative. We give the details to track cancellations in this fixed-size matrix.

For smooth $F$ on $[0,\pi]$ and $h=\pi/n$,
$$
 2\sum_{\ell=1}^n(-1)^{\ell-1}F(y_\ell)
  =\sum_{k=0}^M \frac{\operatorname{sech}^{(2k)}(0)}{(2k)!}
          (h/2)^{2k}\left[F^{(2k)}(0)-(-1)^n F^{(2k)}(\pi)\right]
       +O_F(h^{2M+1})
$$
for each fixed $M$. Indeed form the indicated differential polynomial applied to $F$. Its averages at the two ends of each grid cell agree with $F$ at the midpoint up to $O_F(h^{2M+2})$, by Taylor expansion and $\cosh z\operatorname{sech} z=1$. The alternating sum telescopes. Apply this to $F=w_0 g_i g_j$: at $\pi$ all even derivatives vanish because $w$ is odd at zero and the two factors $g_i,g_j$ have the same parity about $\pi$. At zero the first term is $w_* y^{r_i+r_j}$, proving (Ferm5). Finally
$$
             \operatorname{sech}(t)=
                  \int_{\mathbb R}\frac{e^{itx}}{2\cosh(\pi x/2)}\,dx
$$
by substituting $u=e^{\pi x}$ and using Euler's beta integral and reflection formula. Thus after extracting the nonzero factors $(i\pi/2)^{r_j}$ from both sides, with $i$ the imaginary unit here, (Ferm5) is a positive definite moment matrix of distinct monomials against a strictly positive density, times $w_*>0$.

To conclude (Ferm3), write the graph correction as a row times $R^{-1}$ times a column, as in [(D9)](defect.md). For row index $a$ the row acting on the changed columns consists of the trailing evaluation on $b_j$ minus the flat graph times the leading evaluation on $b_j$. The subtracted old column contributes zero. Up to the column signs in (Ferm4) these entries are a common bounded scalar times $n^{-1/2} f_j((a-1/2)\pi/n)$ by the reflected angle formulas. Likewise for column index $1-b$ the inverse $B_0^{-1}$ on the replaced indices gives, up to the row signs in (Ferm4), a bounded scalar times $n^{-1/2} f_i((b-1/2)\pi/n)$, including a possible common alternating sign. Apply to these vectors exactly the same changes of basis and powers of $n$ as for (Ferm5). Each transformed factor is bounded by $C_s n^{-1/2}(1+a+b)^{r_j}$ in its own coordinate since $g_j(y)=O_s(y^{r_j})$. The inverse of the transformed matrix before the final factor $n$ has norm $O_s(n)$, proving (Ferm3).

## 3. From the extremes to all end profiles

For the three special ends, (Ferm3) gives
$$
                     H_u(P,Q)=1+O_s(e^{-c u/W})                \tag{Ferm6}
$$
for $u/W$ sufficiently large. Also every sequence of widths tending to infinity has a subsequence along which $H_{tW}(P,Q)$ for those ends converge locally uniformly on $\operatorname{Re}t>0$ to analytic functions. To check both assertions, pass to convergent graph entries. Scale rows and columns by the square-root damping factors in (Ferm2), so the sum over squared minors of a damped graph is $\det(I+Z_{\rm damp}^*Z_{\rm damp})$, at most $\exp(\|Z_{\rm damp}\|_{\rm HS}^2)$ by Cauchy–Binet. Its Hilbert–Schmidt norm squared is bounded on every half-plane $\operatorname{Re}t\ge\eta>0$ by (Ferm3) and decays exponentially for large $\operatorname{Re}t$. For the mixed sum use Cauchy–Schwarz. The tail with $E(A,B)>M$ costs an extra factor $e^{-c_1\eta M/2}$ by using half the damping in these estimates. This proves the analytic and large-time claims. In particular none of the analytic limits is identically zero.

At physical times use the extremal cross ratio
$$
     R_u=\frac{H_u(P^+,P^+)H_u(P^-,P^-)}{H_u(P^+,P^-)^2}.
$$
By §1 it is at least one, and for all allowed $P$
$$
                 H_u(P,P)\le R_u^2\,
                 \frac{H_u(P,O)^2}{H_u(O,O)}.                   \tag{Ferm7}
$$
Indeed with $l=\log H_u$ the function $l(P,Q)-l(P^-,Q)$ is increasing in $Q$ with oscillation at most $\log R_u$. For this last bound compare $Q=P^+,P^-$ and increase $P$ to $P^+$. Subtract the analogous statement for $O$ and compare at $Q=P,O$. This uses no comparability of $P$ with $O$.

For $u<u'<2u$, Cauchy–Schwarz in (Ferm2) implies
$$
         H_u(P,O)^2\le H_{u'}(P,P) H_{2u-u'}(O,O).
$$
Use $H_u(O,O)\ge1$. For $u/W$ sufficiently large choose $u'$ a physical time nearest $3u/2$. Then $u'\ge5u/4$ and $2u-u'\ge u/4$. By (Ferm6)–(Ferm7),
$$
              \log H_u(P,P)\le \log H_{u'}(P,P)+C e^{-c u/W}.
$$
Iteration bounds $H_u(P,P)$ uniformly there, since for each fixed width the last diagonal term tends to one as its time tends to infinity.

Finally let $t>0$ be arbitrary. If $H_{tW}(P,P)$ were unbounded, take a diverging sequence and extract the analytic limits above. Choose $0<\tau<t$ so that the limiting mixed extremal function is nonzero at every point $(3/2)^j\tau$, $j\ge0$. This excludes only countably many choices. Use physical times nearest $(3/2)^j\tau W$ for the finitely many steps needed to reach the large-time regime. Every cross ratio in those steps is bounded by the convergence, and every intervening flat diagonal factor is uniformly bounded because its time divided by $W$ stays positive. Thus (Ferm7) and Cauchy–Schwarz bound $H_u(P,P)$ at the initial physical time. The diagonal sum (Ferm2) decreases in $u$, a contradiction. This proves the bound for every $t>0$, and taking $t=\epsilon/c_2$ proves (Ferm1).
