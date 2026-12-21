# Lower bound: uniform information per parallel block

[Science overview](README.md) · [Model](model.md) · [Upper bound](upper-bound.md) · [Interpretation](interpretation.md)

The lower bound covers arbitrary entangled inputs within each parallel block and classical adaptivity between blocks. The main issue is that the normalized tester effects do not form a POVM on independent Choi copies.

The proof has three stages:

- Represent each parallel-block outcome score using an ensemble of normalized tester effects.
- Bound the first Young-diagram row in the average ensemble, using trace preservation. This yields a Fisher-information bound uniform in the block size and accuracy.
- Sum conditional Fisher information and apply a local-prior minimax argument to prove the worst-case diamond-norm lower bound.

The single-slot experiment representation in [Bravo-Prieto, Gong, and Mele](https://arxiv.org/abs/2607.13476) motivates the tester construction. The state-copy results of [Chen, Li, and Liu](https://arxiv.org/abs/2402.16353) and [Keskin et al.](https://arxiv.org/abs/2609.05718) supply relevant Schur–Weyl and Fisher information techniques. The trace-preserving subset estimate below addresses the extra input freedom in the channel setting.

Notation follows the [model](model.md).

## 1. Tester representation and local scores

A general parallel $`t`$-slot experiment has conditional probabilities

**(L1)**

```math
p_J(y)=a^t\mathrm{Tr}(T_yJ^{\otimes t}),\quad T_y\succeq0,\qquad
 \sum_y T_y=\tau^T\otimes I_{B^{\otimes t}},
```

where $`\tau`$ is an arbitrary density matrix on $`A^{\otimes t}`$. This follows by purifying the input+reference and expressing the pure input as $`(V\otimes I)|\widetilde\Omega_{a^t}\rangle`$, with $`V^\dagger V=\tau^T`$, using the unnormalized maximally entangled vector. The effects are the pulled-back output POVM. Arbitrary fresh references are included. The ordering of tensor factors is by channel slot.

Consider the local family

```math
J=I_D/D+E,\quad E\in\mathcal T=\{E=E^\dagger:\mathrm{Tr}_B E=0\},\quad
 I_D/(2D)\preceq J\preceq 2I_D/D.
```

The real dimension of the tangent space is $`p=a^2(b^2-1)\ge3D^2/4`$. Let $`F_1,\dots,F_p`$ be a Hilbert–Schmidt orthonormal basis, and write coordinates of $`E`$ in that basis. Effects of zero trace can be discarded. Define the normalized positive ensemble member

```math
\omega_y= \frac{(\sqrt J)^{\otimes t}T_y(\sqrt J)^{\otimes t}}
       {\mathrm{Tr}(T_yJ^{\otimes t})},\qquad
  G_y=\sum_{i=1}^t \mathrm{Tr}_{[t]\setminus\{i\}}\omega_y.
```

Differentiating each tensor factor gives

**(L2)**

```math
\partial_j\log p_J(y)=\mathrm{Tr}(F_j J^{-1/2} G_y J^{-1/2}).
```

Parseval on the full tangent subspace, and the spectral floor, imply that the trace of the classical Fisher information satisfies

**(L3)**

```math
\mathrm{tr}\,\mathcal I(J)
  \le \|J^{-1}\|_\infty^2\sum_y p_J(y)\|G_y\|_F^2
  \le4D^2\sum_y p_J(y)\|G_y\|_F^2.
```

For a general POVM one can work with the effect densities relative to the finite measure given by their traces; the finite-dimensional full-rank state ensures support-independence. Equivalently, apply the bound to every finite coarse-graining and use the usual supremum property of classical Fisher information. All displayed sums can be replaced by integrals.

The tester family is not a POVM on independent Choi copies in general: the reference input $`\tau`$ can correlate all slots. Consequently the i.i.d. state-tomography Fisher theorem of [Keskin et al.](https://arxiv.org/abs/2609.05718) does not directly settle this model.

## 2. Schur projector bound with arbitrary correlated inputs

Let $`P_\lambda`$ be the Schur–Weyl isotypic projector associated with a partition $`\lambda\vdash t`$ on $`(\mathbb C^D)^{\otimes t}`$. For a unit vector $`v`$, the maximum eigenvalue of $`\sum_i(|v\rangle\langle v|)_i`$ on Schur type $`\lambda`$ is $`\lambda_1`$. This follows from highest-weight/weight majorization: after taking $`v`$ to the first basis vector, its eigenvalues are the first components of representation weights, no larger than the largest highest-weight component $`\lambda_1`$. The operator is permutation invariant, preserving the Schur sectors. Thus

```math
\|G_y\|_\infty=\max_v\mathrm{Tr}\left(\omega_y\sum_i (|v\rangle\langle v|)_i\right)
 \le\sum_\lambda \lambda_1\mathrm{Tr}(P_\lambda\omega_y).
```

Since $`G_y\succeq0`$ and $`\mathrm{Tr}G_y=t`$,

**(L4)**

```math
\|G_y\|_F^2\le t\sum_\lambda\lambda_1\mathrm{Tr}(P_\lambda\omega_y).
```

The mean tilted tester state is

```math
\begin{aligned}
 \Omega_J&=\sum_y p_J(y)\omega_y\\
 &=a^t(\sqrt J)^{\otimes t}(\tau^T\otimes I_{B^{\otimes t}})
                 (\sqrt J)^{\otimes t}.
\end{aligned}
```

**Trace-preserving reduction.** The linear map

**(L5)**

```math
\mathcal R_J(X)=a\sqrt J(X\otimes I_B)\sqrt J
```

from the input space to one complete Choi slot is completely positive, and has $`\mathrm{Tr}\mathcal R_J(X)=a\mathrm{Tr}[X\,\mathrm{Tr}_B J]=\mathrm{Tr}X`$, so is trace preserving. Therefore $`\Omega_J=\mathcal R_J^{\otimes t}(\tau^T)`$, and for every subset $`S`$ of $`L`$ slots,

**(L6)**

```math
\Omega_{J,S}=\mathcal R_J^{\otimes L}((\tau^T)_S).
```

The Choi trace-preservation constraint is essential here: it removes the dependence on all slots outside $`S`$.

### 2.1 Subset symmetrizer domination

Let $`Q_S`$ project the combined $`AB`$ factors in a subset $`S`$ onto their fully symmetric subspace, with identity on other slots. For $`1\le L\le t`$,

**(L7)**

```math
\sum_{\lambda:\lambda_1\ge L} P_\lambda\preceq \sum_{S:\,|S|=L} Q_S.
```

To see this, the RHS is central in the permutation group algebra, hence acts on Specht irrep $`\lambda`$ by the scalar $`\binom tL f^{\lambda/(L)}/f^\lambda`$ when $`\lambda_1\ge L`$, zero otherwise. Here $`f^\lambda`$ counts standard Young tableaux of shape $`\lambda`$, and the dimension of the invariant subspace on restriction to an $`S_L`$ subgroup equals $`f^{\lambda/(L)}`$ by the Young branching rule (the trivial irrep corresponds to a row of length $`L`$). For each standard tableau, record the set of labels in the first $`L`$ boxes of its top row and the standard skew tableau of the remaining boxes after ranking their labels. These records determine the original tableau: the removed boxes necessarily contain their selected labels in increasing order. Thus $`f^\lambda\le\binom tL f^{\lambda/(L)}`$, proving (L7).

### 2.2 Uniform Schur tail

By (L6), and because $`Q_S`$ commutes with the identical operator $`J^{\otimes L}`$, the bound $`J\preceq 2 I_D/D`$ yields

```math
\begin{aligned}
 \mathrm{Tr}(Q_S\Omega_J)
 &\le 2^L\mathrm{Tr}(Q_S\Omega_{0,S}),\\
 \Omega_{0,S}&=(\tau^T)_S\otimes I_{B^{\otimes L}}/b^L.
\end{aligned}
```

This costs only $`2^L`$, not $`2^t`$. Expanding the symmetrizer into permutations and using $`|\mathrm{Tr}[(\tau^T)_S U_\pi^A]|\le1`$, and $`\mathrm{Tr}[U_\pi^B]=b^{c(\pi)}`$, where $`c(\pi)`$ counts cycles, gives

**(L8)**

```math
\begin{aligned}
 \mathrm{Tr}(Q_S\Omega_J)
 &\le \frac{2^L}{L!}\sum_{\pi\in S_L} b^{c(\pi)-L}\\
 &=2^L\binom{b+L-1}{L}b^{-L}.
\end{aligned}
```

The final identity follows from the cycle polynomial $`\sum_\pi x^{c(\pi)}=x(x+1)\cdots(x+L-1)`$.

Combining (L7) and (L8), write $`\mathbb P_J(\lambda)=\mathrm{Tr}(P_\lambda\Omega_J)`$ and bound

**(L9)**

```math
\begin{aligned}
 \mathbb P_J(\lambda_1\ge L)
 &\le \binom tL 2^L\binom{b+L-1}L/b^L\\
 &\le\left[2e^2\left(\frac{t}{L^2}+\frac{t}{bL}\right)\right]^L.
\end{aligned}
```

Taking $`L\ge C(\sqrt t+t/b)`$ with large enough absolute $`C`$ makes the RHS at most $`2^{-L}`$. If this threshold exceeds $`t`$, use the trivial $`\lambda_1\le t`$. The tail-sum identity yields $`\mathbb E_J\lambda_1\le C'(\sqrt t+t/b)`$, uniformly in the arbitrary input state, every such Choi state, and all $`t`$. From (L3),(L4),

**(L10)**

```math
\boxed{\mathrm{tr}\,\mathcal I(J)\le C''D^2 t(\sqrt t+t/b)}.
```

The proof does not require a small product $`\epsilon t`$, nor that the unknown channel have a product Choi tester input. For $`t\le b^2`$ this is $`O(D^2t^{3/2})`$.

## 3. Adaptive transcript and minimax conversion

With classical adaptivity between blocks and parameter-independent internal randomness, the log-likelihood score of the transcript is the sum of its conditional block scores. Each conditional score has mean zero given the earlier history; cross terms vanish. The Fisher information trace thus adds after conditional expectation. For variable blocks with $`t_i\le k`$ and total query count $`N`$ almost surely,

**(L11)**

```math
\mathrm{tr}\mathcal I_{\rm transcript}(J)\le C''D^2 N(\sqrt k+k/b).
```

Early stopping can be padded with dummy rounds carrying no information; random input choices are included in the transcript. No assumption of unbiased output estimation is needed.

For completeness, use a smooth-cutoff Gaussian prior (weakly differentiable suffices) and vector van Trees, rather than extrapolating local information into unsupported minimax claims. Fix an absolute constant $`R`$ large enough, chosen below, and set $`r=R\epsilon/D`$. The prior on the Hilbert–Schmidt coordinates of $`E\in\mathcal T`$ has density proportional to a centered isotropic Gaussian with variance $`\sigma^2`$, multiplied by $`\psi(E)^2`$, where

```math
\sigma=r/(C_0\sqrt D),\qquad
 \psi(E)=\begin{cases}1&\|E\|_\infty\le r/2,\\
 2-2\|E\|_\infty/r&r/2\lt \|E\|_\infty\lt r,\\
 0&\|E\|_\infty\ge r.
 \end{cases}
```

Its support lies in the stated spectral bounds when $`R\epsilon\le1/2`$. For every unit vector $`v`$, the untruncated Gaussian linear form $`v^\dagger E v`$ has variance at most $`\sigma^2`$, since $`\|P_{\mathcal T}vv^\dagger\|_F\le1`$. The usual $`1/4`$-net of the complex unit sphere has at most $`9^{2D}`$ points and $`\|E\|_\infty\le2\max_{v\in\text{net}}|v^\dagger Ev|`$; Gaussian tails and large absolute $`C_0`$ give probability at least $`1/2`$ to $`\|E\|_\infty\le r/2`$, so the normalization multiplier is at most two. The cutoff is Lipschitz in Hilbert–Schmidt coordinates with derivative norm at most $`2/r`$ almost everywhere. Writing its normalized density as $`\pi`$, we have

**(L12)**

```math
I_{\rm prior}=\int\pi\|\nabla\log\pi\|^2=4\int\|\nabla\sqrt\pi\|^2
 \le C_1(p/\sigma^2+1/r^2)\le C_2 D^5/(R^2\epsilon^2).
```

The bound uses the Gaussian second moment $`p\sigma^2`$, the product rule on $`\sqrt\pi`$, and the normalization bound. The density is compactly supported and vanishes on its boundary; the weak gradient is sufficient for integration by parts.

For an estimate in tangent coordinates, vector van Trees in trace form follows directly from integration by parts: write $`S`$ for the joint likelihood+prior score, then $`\mathbb E[(\widehat E-E)\cdot S]=p`$, using the vanishing boundary density, and Cauchy--Schwarz yields

**(L13)**

```math
\mathbb E\|\widehat E-E\|_F^2
 \ge\frac{p^2}{\mathbb E\mathrm{tr}\,\mathcal I_{\rm transcript}(J)+I_{\rm prior}}.
```

The two score contributions have zero cross expectation by the zero-mean likelihood score.

If the query count in an amplified learner is at most
$`D^3/[R^2\epsilon^2(\sqrt k+k/b)]`$, (L11)--(L13) give a lower risk at least $`c_3 R^2\epsilon^2/D`$ for absolute $`c_3>0`$, using $`p\ge3D^2/4`$.

Now suppose an original learner succeeds on every channel in diamond norm at error $`\epsilon`$ with probability $`2/3`$. Success implies trace norm error at most $`\epsilon`$ in normalized Choi state (apply the channel difference to a normalized maximally entangled input). Project each output Choi estimate to a nearest point in the compact promise set in trace norm. By triangle inequality success now implies trace norm error at most $`2\epsilon`$. Repeat the learner independently a constant number of times, such that with probability $`1-\delta`$ a strict majority of the projected estimates are successful; use a pairwise trace-norm medoid by selecting an estimate with a strict majority of estimates, including itself, within $`4\epsilon`$, when such exists. If a majority is successful, such an estimate exists and any such estimate is within $`6\epsilon`$ of truth. Otherwise select arbitrarily. All estimates remain in the promise set, so error operator norm is always at most $`2r`$. Consequently the amplified output has mean squared Hilbert–Schmidt error bounded by

**(L14)**

```math
(2r)(6\epsilon) + \delta D(2r)^2
  =12R\epsilon^2/D + 4\delta R^2\epsilon^2/D.
```

Take $`R`$ a sufficiently large absolute constant and $`\delta`$ sufficiently small absolute constant, so (L14) contradicts the previous lower bound. The repetition overhead is a fixed multiplier; absorb it and $`R`$ into the lower-bound constant, and take $`\epsilon_0\le1/(2R)`$. This proves the [lower bound](model.md#3-lower-bound-for-all-block-sizes) for arbitrary classically adaptive parallel-block learners at fixed small accuracy, with no dependence between accuracy and block length.

[Upper-bound construction](upper-bound.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
