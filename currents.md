# Vanishing fluctuations from bounded end graphs

We finish [the separated changes theorem](defect.md). The argument uses a low-frequency invariance of the limiting end spaces. It does not require the two comparison signs to have identical limiting graphs.

Use indices $l=j-n$ in the spectral basis and the notation of [diagonal-modes §§1–3](diagonal-modes.md). Pass to a common subsequence along which (S1)–(S2) hold in the true model and the end graphs in the two modified systems converge weakly, as in [(D10)](defect.md). Such extraction is possible by boundedness and separability. Denote the two end limits for one fixed sign by $Z_P,Z_Q$. The cut at zero gives the leading and trailing spaces, with block labels $0,1$ respectively.

## 1. Invariance at a wall

For every fixed integer $k\ge1$ put
$$
          (L f)_l=(f_{l-k}+f_{l+k})/2
$$
on the two-sided sequence space. Both limiting graphs are invariant under $L$. To see this, write $Z'$ for a finite end graph, $E'$ for its end matrix, and replace the diagonal values of $C_k$ in each pair of sites $(2j-1,2j)$ by their common midpoint test $\cos((2j-1)k\pi/W)$. The resulting matrix $C^\circ$ preserves the span of $E'$ and differs from $C_k$ in norm by $O_k(1/W)$. Hence the graph is invariant under $V^tD^{-1}C^\circ D V$, which differs from $B_k=V^tC_kV$ by $O_k(1/W)$ in norm by [diagonal-modes §2](diagonal-modes.md). In particular
$$
       (B_k)_{10}+(B_k)_{11} Z'-Z'(B_k)_{00}-Z'(B_k)_{01}Z'
                       =O_k(1/W)
$$
in norm, since the finite graphs are uniformly bounded. At fixed offsets the band matrices agree with $L$ for large widths. Their cross blocks occupy only $k$ indices on each side, so even the quadratic term passes to the limit entrywise. This proves
$$
              L_{10}+L_{11}Z-ZL_{00}-ZL_{01}Z=0                  \tag{D11}
$$
for $Z=Z_P$ or $Z_Q$, the claimed invariance.

## 2. Approaching the bottom

Write $m/W\to t_*>0$. For $t\ge0$ let $A_t$ be $Z_P$ damped by multiplying its entry $(a,1-b)$ by $e^{-2\pi t(a+b-1)}$ for $a,b\ge1$. Define $B_t$ here to be $Z_Q$ damped at time $t_*-t$, for $0\le t\le t_*$. These multipliers are diagonal contractions on both sides. Put
$$
         \Pi_t=\binom{I}{A_t}(I+B_t^t A_t)^{-1}(I,B_t^t),
         \qquad
         Q_t=\begin{pmatrix}I&0\\A_t&0\end{pmatrix}.
$$
The inverses are uniformly bounded including at the endpoints. Indeed the reference product $B_t^t A_t$ for the reflection in (D10) is diagonal nonnegative. By (D10) we can take the separation large enough that the perturbed product differs by less than $1/2$ in norm, simultaneously for the two signs.

For fixed $0<t<t_*$ the mean and variance of $X_k$ at $r/W\to t$ therefore converge to
$$
   \frac e2 {\bf1}_{k\ {\rm odd}}
           +\operatorname{Tr}((\Pi_t-P_0)L),
           \qquad \operatorname{Tr}((I-\Pi_t)L\Pi_t L),           \tag{D12}
$$
respectively. This is the proof of [diagonal-modes §§1–3](diagonal-modes.md) before the use of the explicit block form (D5). More precisely, the two damped finite graphs converge in absolute entry sum by the exponential bounds there and the uniform bound on the initial graphs. Hence their overlap inverses converge in norm after identity padding, and the projection differences from $P_0$ converge in trace norm. The test replacements and the equality of the two trace orders use only these properties and the band structure.

Take $t\downarrow0$. The operators $A_t$ and their adjoints converge strongly by diagonal damping. The $B_t$ converge in trace norm. Consequently $\Pi_t-Q_t$ converges in trace norm to $\Pi_0-Q_0$. Indeed
$$
  \Pi_t-Q_t=\binom{I}{A_t}(I+B_t^t A_t)^{-1} B_t^t(-A_t,I)
$$
and the inverse converges in norm by trace-norm convergence of the product $B_t^t A_t$. Here multiplication by uniformly bounded strongly convergent operators on the left preserves trace-norm convergence, by finite-rank approximation, and on the right one uses strong convergence of adjoints.

In the variance, replacing $\Pi_t$ by $Q_t$ has a trace-class error converging in trace norm, by the same reasoning. At $t=0$ the two operator products each vanish by (D11), since the projections have the same invariant range. For $t>0$ the trace for $Q_t$ itself is
$$
         \operatorname{Tr}\big[(L_{10}+L_{11}A_t
                       -A_t L_{00}-A_t L_{01} A_t)L_{01}\big].
$$
The cross block $L_{01}$ has finite rank, so the trace tends to zero by (D11). This proves vanishing variance without assuming that $A_0$ is trace class.

The mean correction $\operatorname{Tr}((\Pi_t-Q_t)L)$ tends to zero too. At $t=0$ this trace-class operator takes values in the common graph and vanishes on it, hence has zero trace in the orthogonal decomposition by that closed subspace. Thus the limiting mean as $t\downarrow0$ is
$$
          m_k(e)=\frac e2{\bf1}_{k\ {\rm odd}}
                         +\operatorname{Tr}(Z_P L_{01}).         \tag{D13}
$$

## 3. Comparing the two signs

We show that (D13) is independent of $e$. Return to finite width and write subscripts $e$ to indicate the choice of sign. The physical projections
$$
 \begin{aligned}
 P_e&=D_e V_{0,e} V_{0,e}^tD_e^{-1},\\
 Q_e&=E'(V_{0,e}^tD_e^{-1}E')^{-1}V_{0,e}^tD_e^{-1}
 \end{aligned}
$$
are uniformly bounded. Here $Q_e$ is the projection onto the physical end space along the physical trailing space. It is the conjugate by $D_eV_e$ of the finite graph projection with blocks $(I,0; Z',0)$. Thus
$$
        m_k(e)=\lim_{W\to\infty}
                  \operatorname{Tr}(Q_e D_e C_k D_e^{-1}).
$$
Indeed in spectral coordinates this trace is the unperturbed leading trace of $B_k$ plus the finite graph term paired against its cross block.

We need two estimates, with $\|\cdot\|_1$ denoting trace norm,
$$
  \|Q_+-Q_-\|_1=o(W),\qquad
  \|D_+ C_k D_+^{-1}-D_- C_k D_-^{-1}\|_1=O_k(1/W).             \tag{D14}
$$

For the first, $V_{0,e}V_{0,e}^t$ is the positive spectral projection of the tridiagonal matrix $C=S+T$ in [the transfer](diagonal.md). Changing $e$ changes this matrix by rank two with bounded norm. The difference of any fixed polynomial in the matrices has bounded trace norm. Approximate the positive half-line indicator on $[-2,2]$ by a continuous interpolation on $[-\eta,\eta]$, then uniformly by a polynomial to error $\eta$. At most $O(\eta W+1)$ eigenvalues lie in that interval by the explicit angles. Dividing by $W$ and then sending $\eta\downarrow0$ proves the trace-norm difference of the spectral projections is $o(W)$. The same rank-two change in $J$ gives $\|D_+^{\pm1}-D_-^{\pm1}\|_1=O(1)$ by the power series. Hence $\|P_+-P_-\|_1=o(W)$. The physical $Q_e$ have common range and satisfy $Q_e P_e=Q_e$ and $P_e Q_e=P_e$. In particular
$$
                 Q_+-Q_-=Q_+(P_+-P_-)(I-Q_-).
$$
This proves the first estimate.

For the second, write $D_e C_kD_e^{-1}-C_k=[D_e,C_k]D_e^{-1}$. The commutator has norm $O_k(1/W)$. Its difference between signs has trace norm $O_k(1/W)$ as well. Indeed $J_+-J_-$ is diagonal, so $[J_e,C_k]$ is common to the two signs. Expand the commutator of each power using this factor. For the other factors use $\|J_+^a-J_-^a\|_1\le C a 2^a$ by telescoping. The power series converges absolutely even with the two factors of the degree incurred this way. Using the trace bound on the inverse differences proves the second estimate of (D14).

Finally $\operatorname{Tr}(Q_e C^\circ)$ is independent of the sign, since it is the trace of $C^\circ$ restricted to the common invariant range. The norm of $D_e C_k D_e^{-1}-C^\circ$ is $O_k(1/W)$. Subtracting the common trace, (D14) gives $m_k(+)=m_k(-)$.

## 4. Conclusion

In [diagonal-modes §4](diagonal-modes.md) use the positive and negative second parts of the first sine average **minus** its common limiting mean $2m_1(+)/\pi$. This gives zero limiting variance in the true model as $t\downarrow0$. For all higher averages the mean comparison there works unchanged, since the first test has the same limit on both sides. The compact trace argument now proves determinism of the bottom trace, and time reversal gives the same conclusion at the top. The lateral walls have zero trace. Thus every subsequential harmonic shift in (S1) is deterministic and is removed by centering. If there are $o(W)$ changes, (D10) gives the reference reflection, so all means (D13) vanish as in the original diagonal computation. This proves the [claims](defect.md).
