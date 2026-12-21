# Upper bound: robust directional estimation of parallel Choi blocks

[Science overview](README.md) · [Model](model.md) · [Lower bound](lower-bound.md) · [Interpretation](interpretation.md)

The following construction works for **every** channel in the [model](model.md), not just the near-depolarizing family used for the lower bound. It proves the upper bound without a statistical logarithmic factor. It is a query-complexity protocol and does not make an efficiency claim about the classical or known quantum processing.

The algorithm has four steps:

1. Prepare $`k`$ independent maximally entangled input–reference pairs, and apply one channel call to each input. This produces $`k`$ normalized Choi states.
2. Measure the whole block with the debiased Keyl procedure, obtaining a Hermitian matrix estimate $`X`$ of the Choi state $`J`$.
3. Repeat for $`m`$ fresh blocks. Retain the classical matrix estimates. Apply a robust mean estimator to their rectangular reshapes acting on each vector of a fixed net of input directions.
4. Choose a CPTP Choi operator whose reshape is simultaneously close to these directional estimates, and return its channel.

The main issue is controlling diamond error rather than Choi trace error. An ordinary conversion from Choi trace norm to diamond norm may introduce a dimension-dependent factor. Instead, the rectangular reshape links the operational metric directly to the CP covariance of the published estimator.

## 1. Unbiased estimates of the Choi state

Theorems 1.3 and 1.4 of [Pelecanos, Spilecki, and Wright](https://arxiv.org/abs/2510.07788) show that the debiased Keyl estimator $`X`$ on $`k`$ identical copies of an arbitrary state $`J`$ of dimension $`D`$ is Hermitian, unbiased, and obeys the following exact second-moment identity:

**(U1)**

```math
\begin{aligned}
 \mathbb E[X\otimes X]
 &=\frac{k-1}{k}J\otimes J\\
 &\quad+\frac{(J\otimes I+I\otimes J)W}{k}\\
 &\quad+\frac{\mathbb E\ell(\lambda)}{k^2}W
       -\mathrm{Lower}_J.
\end{aligned}
```

Here $`W`$ is the swap operator, $`\lambda`$ is the measured Young diagram, $`\ell(\lambda)`$ is its number of nonzero rows, and $`\mathrm{Lower}_J`$ is a positive linear combination of operators $`(P\otimes P)W`$ with $`P\succeq0`$. Their row-count estimate (Lemma 6.2) supplies

```math
\mathbb E\ell(\lambda)\le2\sqrt k.
```

These facts are inherited from that estimator. Its joint measurement acts on only $`k`$ copies. In particular, the estimate may have negative eigenvalues; physicality is enforced only at the end.

Producing each normalized Choi copy from a known maximally entangled pair costs exactly one invocation of the unknown channel. Thus each estimation block costs $`k`$ channel calls. There is no quantum memory between blocks.

## 2. A completely positive covariance bound

Write $`H=X-J`$, so $`\mathbb E H=0`$. Define the covariance map

```math
\mathcal V(Z)=\mathbb E[HZH].
```

It is completely positive because $`H`$ is Hermitian. To read (U1) in this form, note that a tensor second-moment term $`A\otimes B`$ corresponds to the map $`Z\mapsto AZB`$, by expanding entries and contracting the middle indices. A term $`(P\otimes P)W`$ has entries $`P_{il}P_{kj}`$, with row indices $`i,k`$ and column indices $`j,l`$; contraction with $`Z_{jk}`$ therefore gives $`P\,\mathrm{Tr}(PZ)`$. This is CP when $`P\succeq0`$.

The adjustment from $`\mathbb E[X\otimes X]`$ to the centered moment $`\mathbb E[H\otimes H]`$ leaves a negative CP term $`-JZJ/k`$. The negative terms contained in $`\mathrm{Lower}_J`$ similarly subtract CP maps. Removing them provides a bound in **completely positive order**, meaning that the difference of the maps on the right and left is CP:

**(U2)**

```math
\begin{aligned}
 \mathcal V&\preceq_{\mathrm{CP}}\mathcal W,\\
 \mathcal W(Z)
 &=\frac{J\mathrm{Tr}(Z)+I\mathrm{Tr}(JZ)}{k}\\
 &\quad+\frac{\mathbb E\ell(\lambda)}{k^2}
    I\mathrm{Tr}(Z).
\end{aligned}
```

This is stronger than an inequality tested on individual positive matrices, because it still holds after tensoring with the identity on an extra reference system.

## 3. The diamond-norm reshape

For Hermitian $`H`$ on $`A\otimes B`$, define

```math
\begin{aligned}
 \mathsf R(H)&=(H_{AB}\otimes I_{B'})
        (I_A\otimes|\widetilde\Omega_b\rangle_{BB'}),\\
 |\widetilde\Omega_b\rangle&=\sum_{j=1}^b |j,j\rangle,\\
 \mathsf R(H)&:\mathbb C^a\longrightarrow \mathbb C^{Db}.
\end{aligned}
```

The vector $`|\widetilde\Omega_b\rangle`$ is unnormalized. Contracting the paired indices gives

```math
\mathsf R(H)^\dagger\mathsf R(H)=\mathrm{Tr}_B H^2.
```

Let $`\Phi_H`$ be the Hermiticity-preserving map with normalized Choi operator $`H`$. By the diamond-norm Choi variational characterization,

```math
\begin{aligned}
 \|\Phi_H\|_\diamond
 &=a\max_{\rho\in\mathcal D(A)}\|P_\rho H P_\rho\|_1,\\
 P_\rho&=\sqrt\rho\otimes I_B.
\end{aligned}
```

This formula uses a normalized Choi convention; the factor $`a`$ converts it to the usual unnormalized Choi operator in the diamond norm. Since

```math
\begin{aligned}
 \|P_\rho\|_F^2&=b,\\
 \|H P_\rho\|_F^2
 &=\mathrm{Tr}\big[(\rho\otimes I_B) H^2\big]
 \le\|\mathrm{Tr}_B H^2\|_\infty,
\end{aligned}
```

Schatten Cauchy–Schwarz yields

**(U3)**

```math
\boxed{
 \|\Phi_H\|_\diamond
 \le a\sqrt b\,\|\mathsf R(H)\|.
}
```

This is the norm we control during the classical estimation phase.

## 4. Trace and directional variance

For each unit vector $`v\in\mathbb C^a`$ define the complex random vector

```math
Y_v=\mathsf R(X)v,\qquad
 \mu_v=\mathsf R(J)v.
```

The vector is unbiased and has finite second moment. Interpret its real and imaginary parts as a real vector of dimension $`2Db`$, preserving Euclidean norm. Let $`\Sigma_v`$ denote its real covariance matrix.

**Total variance.** The covariance map comparison (U2) and the input marginal $`\mathrm{Tr}_B J=I_A/a`$ give

```math
\begin{aligned}
 \mathbb E[\mathsf R(H)^\dagger\mathsf R(H)]
 &\preceq\mathrm{Tr}_B\mathcal W(I_D)\\
 &=\left(\frac{2b}{k}+
 \frac{Db\,\mathbb E\ell(\lambda)}{k^2}\right)I_A.
\end{aligned}
```

The real covariance trace satisfies

**(U4)**

```math
\begin{aligned}
 \mathrm{Tr}\,\Sigma_v
 &=\mathbb E\|\mathsf R(H)v\|^2\\
 &\le\frac{2b}{k}+\frac{2Db}{k^{3/2}}\\
 &\le C_1\frac{Db}{k^{3/2}},
\end{aligned}
```

where the last inequality uses $`k\le b^2\le D^2`$.

**Directional variance.** Set

```math
M_v=|v\rangle\langle v|_A
    \otimes|\widetilde\Omega_b\rangle
          \langle\widetilde\Omega_b|_{BB'}.
```

The complex second moment of the centered vector is

```math
\mathbb E[(\mathsf R(H)v)(\mathsf R(H)v)^\dagger]
 =(\mathcal V\otimes\mathrm{id}_{B'})(M_v).
```

Because (U2) holds in CP order, this is bounded above by

```math
\begin{aligned}
 (\mathcal W\otimes\mathrm{id}_{B'})(M_v)
 &=\frac{J\otimes I_{B'}+I_{AB}\otimes J_v^T}{k}\\
 &\quad+\frac{\mathbb E\ell(\lambda)}{k^2}I_{ABB'},\\
 J_v&=(\langle v|_A\otimes I_B)J(|v\rangle_A\otimes I_B).
\end{aligned}
```

The positive matrix $`J_v`$ has trace $`1/a`$; in particular $`\|J_v\|_\infty\le1`$. Also $`\|J\|_\infty\le1`$. Thus the complex second moment has operator norm at most $`2/k+2/k^{3/2}`$.

For the real covariance, a real unit direction corresponds to a complex unit vector $`u`$. Its variance is

```math
\mathbb E\big(\mathrm{Re}\,\langle u,\mathsf R(H)v\rangle\big)^2
 \le\mathbb E|\langle u,\mathsf R(H)v\rangle|^2.
```

So, from the complex second-moment bound,

**(U5)**

```math
\|\Sigma_v\|_\infty\le C_2/k.
```

Importantly, this controls the variance of a direction of one reshaped column $`Y_v`$, not the variance of a random vectorized full matrix. The ratio between the trace bound (U4) and directional bound (U5) enables the high-confidence construction without a statistical logarithm.

## 5. Robust directional means over an input net

Choose a fixed $`1/4`$-net $`\mathcal N`$ of the complex unit sphere in $`\mathbb C^a`$ with $`|\mathcal N|\le9^{2a}`$ (from the real dimension $`2a`$). It can be chosen independently of the channel and the observations.

From $`m`$ independent Choi-block estimates $`X_1,\ldots,X_m`$, form the $`m`$ classical vectors

```math
Y_v^{(i)}=\mathsf R(X_i)v
```

for every $`v\in\mathcal N`$. All directions reuse the **same** matrix estimates. No additional channel calls are performed for additional directions.

For each $`v`$, use the finite-covariance robust Euclidean mean estimator of [Lugosi and Mendelson, Theorem 1](https://arxiv.org/abs/1702.00482). It has an absolute-constant high-probability estimate: for independent real vector observations with mean $`\mu`$ and covariance $`\Sigma`$, given confidence parameter $`0\lt\delta\lt1`$ and $`m\ge C\log(2/\delta)`$, the estimator $`\widehat\mu`$ satisfies

**(U6)**

```math
\|\widehat\mu-\mu\|
 \le C'\sqrt{\frac{\mathrm{Tr}\Sigma+
              \|\Sigma\|_\infty\log(2/\delta)}{m}}
```

except with probability at most $`\delta`$. The estimator works under only a finite second-moment condition and does not require the covariance to be supplied. Its computation is not assumed efficient.

Choose $`\delta=1/(3|\mathcal N|)`$, so $`\log(2/\delta)=O(a)`$. From (U4)–(U5), and since $`k\le b^2`$,

```math
\begin{aligned}
 \mathrm{Tr}\,\Sigma_v+\|\Sigma_v\|_\infty\log(2/\delta)
 &\le C\left(\frac{Db}{k^{3/2}}+\frac a k\right)\\
 &\le C'\frac{Db}{k^{3/2}}.
\end{aligned}
```

To check the last inequality, $`a\sqrt{k}\le Db`$ follows from $`\sqrt k\le b`$ and $`D=ab`$. By a union bound, with probability at least $`2/3`$, all the directional estimates satisfy

**(U7)**

```math
\max_{v\in\mathcal N}
 \|\widehat\mu_v-\mathsf R(J)v\|
 \le C''\sqrt{\frac{Db}{m k^{3/2}}}.
```

Independence between direction estimators is unnecessary for this union bound; independence of the original block samples suffices.

Set the target radius $`\eta=\epsilon/(4a\sqrt b)`$. It suffices to take

**(U8)**

```math
m=\left\lceil C_3
       \frac{D^3}{k^{3/2}\epsilon^2}\right\rceil
```

for a large enough absolute $`C_3`$, since $`a^2 b\cdot Db=D^3`$. The sample-size requirement in (U6) is also met: $`D^3/k^{3/2}\ge a^3\ge a`$, and $`\epsilon\le1`$.

The crucial point is that the needed logarithm of the net size appears only with the smaller directional variance, which has already been absorbed. There is no multiplicative logarithmic term in the query count.

## 6. CPTP reconstruction and query count

The set of CPTP Choi states is compact. Select a minimizer over this set of the reconstruction objective

```math
\widehat J\in\underset{
   K\succeq0,\ \mathrm{Tr}_BK=I_A/a}{\arg\min}
 \ \max_{v\in\mathcal N}
  \|\mathsf R(K)v-\widehat\mu_v\|.
```

Such a minimizer exists because the objective is continuous; computing it is a classical operation. On the successful event in (U7) with radius $`\eta`$, the true $`J`$ is feasible and achieves objective at most $`\eta`$. Hence

```math
\max_{v\in\mathcal N}
 \|\mathsf R(\widehat J-J)v\|\le2\eta.
```

For any linear matrix $`T`$, a $`1/4`$-net of its input unit sphere satisfies

```math
\|T\|\le\tfrac43\max_{v\in\mathcal N}\|Tv\|.
```

Indeed, approximate each unit input to within $`1/4`$, then move the resulting $`\|T\|/4`$ term to the left. Therefore

```math
\begin{aligned}
 \|\widehat\Phi-\Phi\|_\diamond
 &\le a\sqrt b\,\|\mathsf R(\widehat J-J)\|\\
 &\le\tfrac83 a\sqrt b\,\eta
 \le\epsilon.
\end{aligned}
```

This event has probability at least $`2/3`$ for every CPTP channel.

The protocol uses $`m`$ quantum blocks of size $`k`$ and no extra unknown channel calls during its classical phase. From (U8),

```math
\begin{aligned}
 N=mk
 &\le C\frac{D^3}{\sqrt{k}\epsilon^2}+k\\
 &=O\left(\frac{D^3}{\sqrt{k}\epsilon^2}\right),
\end{aligned}
```

because $`k^{3/2}\le b^3\le D^3`$ and $`\epsilon\le1`$. This is the claimed upper bound over all rectangular dimensions with $`k\le b^2`$, and matches the lower bound in this regime.

The debiased Keyl estimator, robust Euclidean mean theorem, and diamond-norm variational identity are established ingredients. The channel-specific part is the CP-order covariance application with the normalized Choi marginal, leading to the anisotropic directional variance and the simultaneous diamond-error reconstruction. The protocol may be computationally expensive: in particular, its classical net may contain exponentially many vectors as a function of the input dimension. Its proven advantage concerns the charged channel queries, not the overall runtime.

[Interpretation and examples](interpretation.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
