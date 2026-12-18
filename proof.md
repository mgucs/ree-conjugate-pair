---
problem: regularized-relative-entropy-entanglement-additivity
date: 2026-12-18
attempter: mgucs
type: full-solution-claim
status: unverified
---

## Summary

Does the regularized relative entropy of entanglement add on two different states? I propose a rank-three two-qutrit counterexample for **separable** alternatives. The argument is AI-assisted and awaits independent review. Write
$$
 e(\sigma)=\lim_{n\to\infty}\frac1n
 \inf_{\xi\in\mathrm{SEP}}D(\sigma^{\otimes n}\Vert\xi)
$$
with natural logarithms and every copy of a given laboratory grouped together. Conjugation is entrywise in the computational basis. The proposed separation is
$$
 e(\rho\otimes\bar\rho)=\log 3 < 2e(\rho)=e(\rho)+e(\bar\rho).
$$

## Approach

Use indices in $\mathbb F_3$. Fix $z=10^{-3}\exp(i\pi/12)$ once and for all. Set
$$
 \ell=\frac{(z,1,-1)}{\sqrt{2+|z|^2}},\qquad
 |T\rangle=\frac1{\sqrt3}\sum_{j,d}\ell_d|j,j+d,j-d\rangle_{ABC},
 \qquad \rho_{BC}=\operatorname{Tr}_A |T\rangle\langle T|.
$$
The three slices have disjoint supports and equal norms. Thus $P=3\rho$ is a rank-three projector and the nonzero eigenvalues of $\rho$ are all $1/3$. Each single-party marginal of $T$ is $I/3$. The pair uses the cut $BB':CC'$. The reflection argument in the project manuscript motivates testing conjugate pairs. No Bell-diagonal or twirling assumption is used here.

## Claims

1. **[sketch]** The conjugate pair admits a separable comparison with asymptotic cost at most $\log 3$ per pair (§1). This direction suffices for the proposed counterexample.
2. **[sketch]** The two-copy argument (§§2–4) would give the reverse bound and a non-strict estimate for a single input.
3. **[sketch]** The argument for a uniform strict improvement is the main claim submitted for scrutiny (§§4–11). The conclusion depends on the entire chain.

**First question for a referee.** Does the argument give a single $c>0$ such that, for every $n\ge1$ and all unit vectors $b\in B^{\otimes n}$ and $c'\in C^{\otimes n}$,
$$
 \langle b\otimes c'|P^{\otimes n}|b\otimes c'\rangle
 \ \le\ 3^{-n/2}e^{-cn}\ ? \tag{1}
$$
Within a laboratory the vectors may be arbitrarily entangled. The key checks are the passage from a regularized bound to two copies (§3), the order of limits (§5), and the passage from a list of outcomes to an affine constraint (§§6–8).

## Details

### 1. The entropy comparison for a conjugate pair

For a positive test $X$, let $h(X)$ be its largest expectation on unit product vectors over the specified laboratories. The binary measurement of $P^{\otimes n}$ accepts $\rho^{\otimes n}$ with certainty and accepts a separable state with probability at most $h(P^{\otimes n})$. Thus (1) would imply $e(\rho)\ge\frac12\log 3+c$. Conjugation preserves both the divergence and separability.

**Upper bound for the pair.** Put $\tau=\rho\otimes\bar\rho$. For $n\ge2$ set
$$
 R=P+e^{-1/\sqrt n}(I-P),\qquad R^{\otimes n}=e^{-N/\sqrt n},
 \qquad N=\sum_{i=1}^n(I-P)_i .
$$
Average the unnormalized projector onto the vectorization of $R^{\otimes n}$ over permutations of the second half. The result $Q$ is dominated by $9^n e^{O(\sqrt n)}$ times a separable state. Indeed, the vectorization of $I$ is a product across the cut of norm 3. The perturbation is a sum of products of total norm $O(n^{-1/2})$ in a fixed basis. Taking powers, applying weighted Cauchy–Schwarz to the sum and averaging local permutations gives the assertion.

Decompose the first half into $\bigoplus_\lambda U_\lambda\otimes V_\lambda$ for the permutation action, with inequivalent irreducibles $V_\lambda$. Counting orbits on pairs of words gives $\sum_\lambda(\dim U_\lambda)^2=\operatorname{poly}(n)$ up to a polynomial bound. Since $\dim\ker N=3^n$, some block meeting the kernel has $d=\dim V_\lambda\ge3^n/\operatorname{poly}(n)$. There $N=N_\lambda\otimes I_d$. Write $A=e^{-N_\lambda/\sqrt n}$ and $Z=\operatorname{Tr}A^2\ge1$. Schur averaging yields
$$
 Q\ge dZ\,Y,\qquad Y=\frac{|A\rangle\langle A|}{Z}\otimes\frac{I_d}{d}\otimes\frac{I_d}{d},
$$
where $|A\rangle$ denotes vectorization. By operator monotonicity of the logarithm, $E_R(Y)\le n\log3+O(\sqrt n)$ and $S(Y)=2\log d\ge2n\log3-O(\log n)$. The expected number of sites outside the support in either half is $O(\sqrt n\log n)$ since
$$
 \log Z+2\operatorname{Tr}(N_\lambda A^2/Z)/\sqrt n=S(A^2/Z)\le\log\dim U_\lambda.
$$
Take $\rho_n=(1-1/n)\rho+I/(9n)$ and $\tau_n=\rho_n\otimes\bar\rho_n$. The costs of $-\log\rho_n$ on and off $P$ are $\log3+O(1/n)$ and $\log(9n)$. Hence the cross entropy against $\tau_n^{\otimes n}$ is at most $2n\log3+O(\sqrt n\log^2 n)$, so $\Delta=D(Y\Vert\tau_n^{\otimes n})=O(\sqrt n\log^2 n)$. The chain rule and Pinsker give
$$
 \sum_i\|Y_{\le i}-Y_{<i}\otimes\tau\|_1
 \le\sqrt{2n\Delta}+n\|\tau_n-\tau\|_1=O(n^{3/4}\log n).
$$
Independently replace each pair in the separable comparison for $Y$ by $I/81$ with probability $1/n$, costing $O(1)$ overall. The resulting $\sigma$ lies between $1/n$ and $81^2$ times $(I_i/81)\otimes\sigma_{\ne i}$ in operator order. Its log differs from that reference log by $O(\log n)$ in norm. The reference term cancels when telescoping $Y_{\le i}\otimes\tau^{\otimes(n-i)}$ one site at a time. Using the entropy upper bound from the cross entropy gives $E_R(\tau^{\otimes n})\le n\log3+O(n^{3/4}\log^2 n)$.

### 2. A proposed two-copy lemma · tensor products of supports

For a fixed number $s$ of laboratories define
$$
 h_\infty(X)=\lim_n h(X^{\otimes n})^{1/n},\quad
 b_0(X)=\sqrt{h(X\otimes\bar X)},\quad f(X)=\sqrt{h_\infty(X\otimes\bar X)} .
$$
The limit follows from supermultiplicativity. Cauchy–Schwarz in local Schmidt bases gives $h(X\otimes Y)\le b_0(X)b_0(Y)$. The two sums of squared matrix entries, weighted by products of the row and column Schmidt coefficients, are admissible expectations on the corresponding conjugate pairs. Taking powers gives $h_\infty(X\otimes Y)\le f(X)f(Y)$.

Apply this to $X\otimes\bar X$ and $Y\otimes\bar Y$. Each is locally equivalent to its conjugate, so the reverse bound follows by products of optimizers. Thus $f$ is multiplicative. We have $h\le h_\infty\le f$ and $b_0\le f$. Expanding tensor powers of $(X+Y)\otimes\overline{(X+Y)}$ and bounding every word by $f$ gives subadditivity. Order monotonicity and contraction under local compressions follow from the definition.

**Dual supports.** Let $\mathcal C$ consist of $S\ge0$ such that $\operatorname{Tr}SX\le f(X)$ for all $X\ge0$ on the system in question. This set is compact. A supporting hyperplane at $U>0$ has a positive representative by monotonicity and gives $f(U)=\max_{S\in\mathcal C}\operatorname{Tr}SU$ by homogeneity. At the boundary use $0\le f(U+\delta I)-f(U)\le\delta$.

To show closure under tensor products, fix any joint $Z\ge0$. For $\epsilon>0$ maximize over admissible $S,T$ the expression
$$
 \operatorname{Tr}Z(S\otimes T)+
 \epsilon(\operatorname{Tr}S+\operatorname{Tr}T+\|S\|_2^2+\|T\|_2^2).
$$
Here $\|\cdot\|_2$ is the ordinary Hilbert–Schmidt norm. Contract $Z$ with $T$ to obtain $Z_T$. With $U_0=Z_T+\epsilon I+2\epsilon S$, maximality gives
$$
 \operatorname{Tr}U_0(S'-S)\le-\epsilon\|S'-S\|_2^2
 \quad(S'\in\mathcal C).
$$
Thus $U=U_0/f(U_0)$ has unique support $S$. When $\operatorname{Tr}SA=0$ for Hermitian $A$, maximizing a linear term minus this quadratic gives $f(U+tA)\le1+C_A t^2$ near zero. Define $V$ similarly with support $T$.

Average a support $R_n$ for $U^{\otimes n}\otimes V$ over permutations of the first $n$ factors. Contracting all but one factor with their tests gives $S$ or $T$ by multiplicativity and uniqueness. Sandwich $R_n$ by the square root of the test to get a state $\omega_n$. For $B=U^{-1/2}AU^{-1/2}$,
$$
 \operatorname{Tr}\omega_n[(I+tB)^{\otimes n}\otimes I]\le(1+C_A t^2)^n,\qquad
 \operatorname{Tr}\omega_n\left(n^{-1}\sum_i B_i\right)^2
 \le\frac{\|B\|_\infty^2+2C_A}{n}.
$$
The second bound compares second derivatives at zero. Symmetry and Cauchy–Schwarz force correlations of each centered first-site observable with the last site to vanish in the limit. Undo the invertible filters. The contraction with $n-1$ copies of $U$ is admissible and converges to $S\otimes T$. Thus the maximizing pair satisfies $\operatorname{Tr}Z(S\otimes T)\le f(Z)$. Sending $\epsilon$ to zero gives the same bound for the unperturbed maximum, for every $Z$.

### 3. From an asymptotic support to a single pair

**Approximation on a subset.** For fixed site dimension $d$ and any $\eta>0$, the proposed argument uses a set $K$ of $k\ge c(d,\eta)n$ sites of an arbitrary state $\omega$ with
$$
 D(\omega_K\Vert\sigma)\le\eta k,\qquad
 \sigma=\sum_zp_z\bigotimes_{i\in K}\sigma_{iz},\qquad \#z\le e^{\eta k}.
$$
Here is the scale selection. Let $b(u),a(u)$ denote mean single-site conditional entropies given $u$ random other sites kept quantum or measured by a fixed informationally complete measurement with $l$ outcomes. Both decrease. For $r=Cu$, we have $a(r)\le b(u)+\delta$ for large enough $C$. Indeed, measure $r$ sites successively. Their total information about a disjoint quantum block of size $u$ is at most $u\log d$. At a random step, conditional on earlier outcomes, Pinsker and finite-dimensional linear reconstruction give mean distance of the unmeasured site and block from their product $O_d(\sqrt{\log d/C})$. Conditional entropy continuity in the site dimension then bounds their mean conditional mutual information by $\delta$. Dropping earlier outcomes when conditioning on the quantum block gives the stated direction.

Choose $k=Br$ with $\log l/B\le\eta$. With integer $Q=(B+1)C$ use $J>2\log d/\delta$ scales starting at $\lfloor(n-1)/Q^J\rfloor$ with ratio $Q$. On one scale $b(u)-b(k+r)\le\delta$ by telescoping. After measuring $r$ sites the mean sum of individual entropies of the other $k$ sites minus their joint entropy is at most $k(a(r)-b(k+r))\le2\delta k$ by the chain rule. Choose $2\delta\le\eta$ and an admissible set, then mix the products of the conditional marginals by convexity of relative entropy.

**Smoothing.** Suppose $f(X)=1$ but $q=b_0(X)<1$ for nonzero $X$. Vectorizing local square roots gives, for any product density $R$ across the laboratories and positive $Z$,
$$
 \operatorname{Tr}(\sqrt R\,\bar X\sqrt R\,Z)\le h(X\otimes Z)\le q f(Z).
$$
Thus the filtered matrix divided by $q$ is a support in $\mathcal C$. Take optimizing vectors for $H=h(X^{\otimes n}\otimes Y)$, discard the $Y$ systems and apply the subset argument with one whole copy of $X$ as a site. In each laboratory reshape the conjugated vector into a matrix $a$ with output on the same $K$. Partial trace and conjugation give $D(aa^*\Vert\sigma_{\rm loc})\le\eta k$.

For $v>0$ the positive part $\Delta=(aa^*-e^{vk}\sigma_{\rm loc})_+$ has trace at most $(\eta k+\log2)/(vk)$ by the binary test of its support. Factoring through the row of weighted square roots including $\sqrt\Delta$ by its pseudoinverse yields
$$
 a=e^{vk/2}\sum_z\sqrt{p_z}\sqrt{R_z}C_z+E,\qquad
 \|C_z\|_\infty\le1,\quad \|E\|_2^2\le\operatorname{Tr}\Delta ,
$$
where each $R_z$ factors over $K$. Dropping all errors changes the norm after applying the square root of the test by at most $[(1+\max\|E\|_2)^s-1]\sqrt H$, by expansion and optimality. Choose $v$ and then $\eta$ so this is at most $\sqrt H/2$ for large $n$ and $s(v+\eta)<-\log q$.

Each unweighted term has squared norm at most $q^k f(Y)$ by §2 applied to the $k$ filtered matrices and a local compression of $X^{\otimes(n-k)}\otimes Y$. Since $\sum_z\sqrt{p_z}\le e^{\eta k/2}$ per laboratory, $H\le4e^{s(v+\eta)k}q^k f(Y)$. Taking $Y=\bar X^{\otimes n}$ contradicts $f(X)=1$. This is the proposed proof of $b_0=f$.

### 4. Local stability and a tree estimate for unrestricted vectors

Let $t(F)$ denote the largest absolute product amplitude of a tensor $F$. Vectorization and Cauchy–Schwarz in the polar decompositions of local matrices give
$$
 \mathcal L(F)=f(|F\rangle\langle F|)=t(F\otimes\bar F)
 =\max_{H_j\ge0,\ \operatorname{Tr}H_j^2=1}\langle F|\bigotimes_j H_j|F\rangle .
$$
By §§2–3 this is multiplicative and dominates $t(F)^2$. Write $D_0=3^{3/4}T$, $\tau_3=\operatorname{Tr}/3$, $h_2(X)^2=\tau_3(X^2)$ and $u(X)=h_2(X-\tau_3(X)I)$ for Hermitian $X$. For positive $H_j$ with $h_2(H_j)=1$, the local estimate is
$$
 \langle T|H_1\otimes H_2\otimes H_3|T\rangle
 \le 1-0.03\sum_j h_2(H_j-I)^2 . \tag{2}
$$
At $z=0$, $T$ is the normalized determinant. Diagonalize one $H$ by a common rotation. The diagonal block of the remaining bilinear form has zero diagonal and edge weights $H_{ii}/2$ opposite vertex $i$. Its norm $g\in[\sqrt3/2,1]$ obeys $4g^3-3g=\det H$. The off-diagonal block has norm at most $\sqrt3/2$. By the arithmetic mean bound on the pairwise eigenvalue products,
$$
 1-g\ge(1-\det H)/9\ge(1-(\tau_3 H)^2)/6
 \ge(1+1/\sqrt3)h_2(H-I)^2/12.
$$
Average over the three choices. For the perturbation $\delta=\|T-T_{\rm det}\|_2<0.000708$ (with $T_{\rm det}$ the determinant tensor), linear terms vanish by flat marginals. With $x_j=h_2(H_j-I)\le1$ the loss is at most $6\delta\sum_{i<j}x_ix_j+2\sqrt{27}\delta x_1x_2x_3$. This leaves (2). The traceless pair norm is at most $1/2+6\delta\le0.506$, starting from $-\tau_3(XY)/2$.

Thus $\mathcal L(D_0)=1$. Contraction of the purifying leg gives $\alpha_n=t(D_0^{\otimes n})^2=3^{n/2}h(P^{\otimes n})\le1$. Similarly $h((P\otimes\bar P)^{\otimes n})=3^{-n}$ since $t(D_0\otimes\bar D_0)=1$ and the powers are bounded above by $\mathcal L$ and below by products. This gives the pair lower bound by §1.

**Assume (1) fails.** Supermultiplicativity gives $-\log\alpha_n=o(n)$. Choose optimizers $a,b,c$ of positive amplitude. For fixed $s$, any $w_j$ chosen with repetition from these vectors and their conjugates, and arbitrary site tensors $F_i$, the proposed estimate is
$$
 \left|\left\langle\bigotimes_{j=1}^s w_j\middle|\bigotimes_{i=1}^n F_i\right\rangle\right|
 \le e^{o(n)}\prod_i3^{-s/4}\|F_i\|_2. \tag{3}
$$
Substitute $(I\otimes\langle b|\otimes\langle c|)D_0^{\otimes n}=\sqrt{\alpha_n}\,a$ and cyclic or conjugate versions for $l$ levels. The squared amplitude gains $\alpha_n^{s(2^l-1)}$. Bound it by $\mathcal L$ sitewise. Leaf filters are $X/\sqrt3$. The recursion gives $Z/\sqrt3$ with $\tau_3(HZ)=\langle T|H\otimes X\otimes Y|T\rangle$ up to transpose or conjugation. By (2), $h_2\le1$ throughout and the sum of squared traceless norms below a root is bounded by $-\log h_2(Z_{\rm root})/0.03$, by normalizing the children and summing losses. If root norms stay bounded away from zero, a level in the deeper half has sum $O(1/l)$. Since $u(Z)\le0.506(u(X)+u(Y))+\sqrt{27}u(X)u(Y)$ and $\sqrt2\cdot0.506<1$, this sum contracts toward the root. Thus root operator norms before division are at most $1+o_l(1)$. Send $n$ to infinity first, then $l$, giving (3).

### 5. Weyl convolution and the order of limits

Let $G=\mathbb F_3^2$, $\omega=e^{2\pi i/3}$ and $W_{u,v}|j\rangle=\omega^{v(j+u/2)}|j+u\rangle$. Write $W_xW_yW_x^*=\omega^{[x,y]}W_y$ and $W_{\mathbf x}=\bigotimes_i W_{x_i}$. For $\chi(\mathbf x)=\langle a|W_{\mathbf x}|a\rangle$ put
$$
 Z_a(f)=\sum_{\mathbf x}|\chi(\mathbf x)|^2\prod_i f(x_i),\qquad
 |Z_a(f)|\le e^{o(n)}\|f\|_2^n .
$$
Indeed, the four-leg test $\sum_x f(x)W_x\otimes W_x^*$ has Hilbert–Schmidt norm $3\|f\|_2$, so (3) applies. Call an even law $p$ saturated if $\log Z_a(\sqrt p)=o(n)$. Start with
$$
 p(x)=|\gamma_x|^2/3,\qquad \gamma_{u,v}=\langle\ell|W_{u,2v}|\ell\rangle .
$$
Parseval gives normalization. On cyclically ordered legs the expectation of $W_x\otimes W_y$ vanishes unless $x+y=0$, when it is $\gamma_x$. Expanding $3^{3/2}\rho$ and using Cauchy–Schwarz gives $\alpha_n\le\sqrt{Z_b(\sqrt p)Z_c(\sqrt p)}$ and cyclic variants, hence saturation for all three.

**Two operations.** Let $\mathcal F f(x)=\frac13\sum_y\omega^{[x,y]}f(y)$. Expansion of $\operatorname{Tr}(\sigma W_{\mathbf x}\sigma W_{\mathbf x}^*)$ for $\sigma=|a\rangle\langle a|$ gives $\mathcal F^{\otimes n}|\chi|^2=|\chi|^2$. Thus $p\mapsto|\mathcal F\sqrt p|^2$ preserves saturation by the triangle inequality and unitarity.

For a fixed even $m$ set $r=p^{*m}$, $f=\sqrt p$ and use a subscript $n$ for product functions. Let $H=\sum_{\mathbf x} f_n(\mathbf x)\overline{\chi(\mathbf x)}W_{\mathbf x}$ and $H^m=\sum_{\mathbf z}c_{\mathbf z}W_{\mathbf z}$. Hermiticity, Jensen and Cauchy–Schwarz give
$$
 Z_a(f)^{2m}\le|\langle a|H^m|a\rangle|^2
 \le Z_a(\sqrt r)\sum_{r_n(\mathbf z)>0}|c_{\mathbf z}|^2/\sqrt{r_n(\mathbf z)}.
$$
The last sum is an expectation on $2m$ copies of $a$. If $\phi(x)$ is the phase in $\prod_j W_{x_j}=\phi(x)W_{\sum_jx_j}$, the local coefficient of $\bigotimes_j W_{x_j}^*\otimes\bigotimes_j W_{y_j}$ for $\sum x_j=\sum y_j=z$ with $r(z)>0$ is
$$
 \frac{\phi(x)\overline{\phi(y)}}{\sqrt{r(z)}}\prod_j f(x_j)f(y_j).
$$
All others vanish. Their squared moduli sum to $\sum_{r(z)>0}r(z)^2/r(z)=1$. The Hilbert–Schmidt norm $3^m$ cancels $3^{-4m/4}$ in (3). Thus $r$ is saturated.

**Selecting a line.** For the initial law, $\lambda_x=3\mathcal Fp(x)=3p(x)$ by evenness and $p(0)=1/3$. With $r_0=|z|$, the four nontrivial values have denominator $(2+r_0^2)^2$ and numerators
$$
 (1-r_0^2)^2,\qquad 1+4r_0^2\sin^2(\pi/12-2\pi j/3),\quad j=0,1,2.
$$
The unique maximizing line is $L=\langle(1,2)\rangle$ because $j=1$ maximizes the sine square and $\gamma$ uses $2v$. Write $\lambda$ for its value. Taylor expansion at $1/9$ gives $\mathcal F\sqrt{p^{*m}}(x)=\lambda_x^m/2+O(\lambda^{2m})$ for $x\ne0$. Thus $q_m=|\mathcal F\sqrt{p^{*m}}|^2$ puts mass $a_m\sim\lambda^{2m}/2$ on $L\setminus\{0\}$ and $d_m=o(a_m)$ outside $L$. Choose even $j_m$ with $j_ma_m\to\infty$ and $j_md_m\to0$. Then $r_m=q_m^{*j_m}$ tends to uniform on $L$. The escape probability is at most $j_md_m$, and conditional nontrivial frequencies on the line are $(1-3a_m/(2(1-d_m)))^{j_m}$. Each $r_m$ is saturated with both integers fixed before $n\to\infty$.

### 6. From a collision estimate to conditional laws

Let $P_A,P_B,P_C$ be the distributions of $a,b,c$ in the common eigenbasis of the line. On a coset of $L^n$, Parseval gives $\sum|\chi|^2=3^n\sum_yP_A(y)P_A(y+t)\le3^n\sum_yP_A(y)^2$ for the associated shift $t$. Consequently for $g\ge0$,
$$
 Z_a(g)\le3^n\sum_yP_A(y)^2\left(\sum_{C\in G/L}\max_{x\in C}g(x)\right)^n .
$$
Use $g=\sqrt{r_m}$, take the lower limit in $n$ of the logarithm per site, then send $m$ to infinity. The bracket tends to $1/\sqrt3$. For the reverse bound apply (3) to point projectors. More generally, for the law $P$ of any subset of $k$ sites of any optimizer and any law $R$,
$$
 \max_x P(x)\le3^{-k/2}e^{o(n)},\qquad
 D(R\Vert P)\ge\tfrac12\sum_{i=1}^k(\log3-H(R_i))-o(n). \tag{4}
$$
Insert diagonal entries $\sqrt{3R_i(j)}$ in (3) with two legs and identities elsewhere, then use the variational bound for relative entropy. The error is uniform in $R$. Write $M=3^{n/2}$. Now $\sum P_A^2=M^{-1}e^{o(n)}$. Put $u=\frac12\sum P_A^2$ and $S=\{y:P_A(y)\ge u\}$. Then $|S|\le1/u$ and $P_A(S)\ge u/\max P_A=e^{-o(n)}$.

**Changing basis.** The matrix $U_{aj}=3^{-1/2}\omega^{aj-j^2}$ diagonalizes $W_{1,2}$. Applying $U^{\otimes3}$ preserves the zero-sum form and replaces the coefficient by
$$
 \ell'_e=3^{-1/2}\sum_d\ell_d\omega^{d^2-ed}
 =\frac{(z,z+w,z-w)_e}{\sqrt{3(2+|z|^2)}},\qquad w=1-\omega^2 .
$$
From now on $p_j=|\ell'_j|^2$ is a three-letter law. All entries are positive and distinct, and $\|p-(0,1/2,1/2)\|_1<0.0015$.

**Conditional laws.** On $x+y+z'=0$ let $(X,Y,Z)$ have law proportional to the weights below, whose sum is $Z_*$.
$$
 1_S(x)P_A(x)\sqrt{P_B(y)P_C(z')}\prod_i\sqrt{3p(y_i-x_i)}.
$$
The optimizer equation, the triangle inequality and Hölder give $Z_*\ge3^{n/4}\sqrt{\alpha_n}P_A(S)^{3/2}/\sqrt{|S|}\ge e^{-o(n)}$. For $V=Y,Z$ respectively let $p_V(d)=p(d),p(-d)$ and $P_V^0=P_B,P_C$. Put
$$
 J_V=D(P_{XV}\Vert P_A P_V^0)-\tfrac12\sum_i\mathbb E\log(3p_V(V_i-X_i)).
$$
The mean of the two $J_V$ equals $-\log Z_*$. By (4) conditionally on $X$,
$$
 J_V\ge D(P_X\Vert P_A)+\tfrac12\sum_i\mathbb E D(P_{V_i-X_i\mid X}\Vert p_V)-o(n).
$$
Reversing the conditioning gives the same bound with $D(P_V\Vert P_V^0)$ and condition $V$. Thus each displayed divergence or sum is $o(n)$. Single letters approach uniformity on average by (4). Pinsker and bounded $\log p$ give $I(X:V)=n(\log3-H(p))/2+o(n)$. The list and point bound give $H(X)=\log M+o(n)$, hence $H(X\mid V)=nH(p)/2+o(n)$.

### 7. Entropy transfer and mixing at a fixed sum

Starting from $V_0=Y$, alternate the two conditionals of $Y,Z$ for $m$ steps and label edges $X_j=-V_{j-1}-V_j\in S$. For each fixed $m$,
$$
 H(V_0,X_1,\ldots,X_m)=H(Y)+mnH(p)/2+o(n).
$$
On average the columns approach the model with uniform $v_0$ and $v_j=v_{j-1}+(-1)^{j-1}d_j$ for independent $d_j\sim p$, since $Z-Y=Y-X=X-Z$ and §6 controls the letter given the preceding word. For $x_j=-v_{j-1}-v_j$, (4) conditional on preceding labels gives
$$
 H(X_1,\ldots,X_m)\le(n/2)H(x_1,\ldots,x_m)+o(n)
 \le(n/2)(\log3+mH(p))+o(n).
$$
Indeed the mean divergence on the left of (4) for each label equals its mutual information with the past plus $o(n)$. Also $H(V_0\mid X_1,\ldots,X_m)\le nH(v_0\mid x_1,\ldots,x_m)+o(n)$. The latter single-letter uncertainty vanishes as $m$ grows. A wrong initial shift $a$ translates all oriented increments by $a$. The three shifted laws differ, so empirical frequencies distinguish them and Fano's inequality applies. Take $n$ first, then $m$, to get $H(Y)=H(Z)+o(n)=\log M+o(n)$ using (4) for the lower bound.

**Counting.** Since $-\log P_B(Y)-\log M\ge-o(n)$ with mean $o(n)$, retain a list $B$ of mass $1-o(1)$ under $Y$ with uniform $P_B(y)=M^{-1}e^{o(n)}$. Do likewise for $C$. Both sizes are $Me^{o(n)}$. For any fixed tuple $W$ of words on these lists, (4) and the chain rule, weakening earlier words to their current letters, give
$$
 H(W)\le\tfrac12\sum_i H(W_i)+o(n). \tag{5}
$$
This holds conditionally too. For a nonnegative letter tensor $F$ of counting norm $\|F\|_2=1$ let $Z_n(F)=\sum_{W\ {\rm on\ lists}}\prod_i F(W_i)$. Under the normalized weights,
$$
 \log Z_n(F)=H(W)+\mathbb E\sum_i\log F(W_i)
 \le-\tfrac12\sum_i D(P_{W_i}\Vert F^2)+o(n).
$$
Call $F$ saturated when $\log Z_n(F)=o(n)$. This requires equality to $o(n)$ in (5) and average column convergence to $F^2$. Conversely a law on the support with these properties suffices by the variational lower bound. At equality every subtuple also attains equality. For any split $(W',W'')$, $\sum_i I(W''_i:W'\mid W'_i)=o(n)$ by the chain rule in (5).

**Initial tensor.** Use $q_d=\sqrt{p(-d)}$ because the difference is now $Y-Z$. Restriction to $B\times C$ changes entropy by $o(n)$. Its value is $\log M+nH(p)/2+o(n)$. The variational bound gives $\sum_{b\in B,c\in C,-b-c\in S}\prod_i q_{b_i-c_i}\ge Me^{-o(n)}$. Squaring and using Cauchy–Schwarz over the at most $|S|$ sums proves saturation of
$$
 F_q(b,c,b',c')=3^{-1/2}1_{b+c=b'+c'}q_{b-c}q_{b'-c'}. \tag{6}
$$

### 8. From fixed sums to affine concentration

**Mixing.** Suppose a saturated symmetric matrix $K$ on pairs $(b,c)$ has positive entries exactly for equal sums. Assume its entrywise square $Q$ has marginal $\tilde q_{b-c}^2/3$. Form a stationary chain on $B\times C$ with adjacent law proportional to $\prod_i K(W_i,W'_i)$ and a single-letter chain with adjacent law $Q$. By §7,
$$
 \sum_i\mathbb E D(P_{W'_i\mid W}\Vert Q_{W'\mid W_i})
 =\sum_i I(W'_i:W\mid W_i)
 +\sum_i [D(P_{W_i,W'_i}\Vert Q)-D(P_{W_i}\Vert Q_W)]=o(n).
$$
For each fixed path length the column laws therefore approach the model on average by the chain rule and convexity. Path entropy is the sum of edge entropies minus internal vertex entropies in both chains. Thus (5) holds at equality up to $o(n)$ for the path, hence for its endpoints. This saturates the square root of the model endpoint law. As the path length tends to infinity, the three-state chain within each sum mixes, giving saturation of $F_{\tilde q}$. All endpoint kernels have the same support for positive lengths. On it uniform log error $\delta$ changes $n^{-1}\log Z_n$ by at most $\delta$. No mixing rate on the long words is needed.

**Reshuffling.** Regard (6) as a symmetric matrix $R$ with row $(b,c')$ and column $(b',c)$. Put $h=b-c'=b'-c$ and $d=b'-b$. The entries are $q_{h-d}q_{h+d}/\sqrt3$. For $w=1_{B\times C}$,
$$
 \langle w,R^{\otimes n}w\rangle\le\langle w,|R|^{\otimes n}w\rangle .
$$
The spectral absolute value preserves Hilbert–Schmidt norm. Write $s_i=q_i^2$, $e_i=\sqrt{s_{i+1}s_{i-1}}$. Apart from $1/\sqrt3$, block $i$ has diagonal $s_i$ and off-diagonal $e_i$. After taking the absolute value these become $A_i,B_i$, unchanged for $s_i\ge e_i$ and otherwise $(4e_i-s_i)/3,(2s_i+e_i)/3$. Both are positive. Returning to the original grouping gives diagonal $A_i$ and the two other indexed $B_j$ in row $i$. Mixing now replaces $s$ by
$$
 \delta_i=e_i^2-B_i^2=\tfrac49(e_i-s_i)_+(2e_i+s_i),\quad
 \Delta=\sum_i\delta_i,\qquad s'_i=s_i+3\delta_i-\Delta .
$$
Since $2e_i\le1-s_i$, one gets $9\delta_i^2\le2(1-3s_i)\delta_i$ and $\sum_i(s'_i)^2-\sum_i s_i^2\le-3\Delta^2$. Limit points satisfy $s_i\ge e_i$ for all $i$, leaving the uniform law or a point mass. The initial sum of squares excludes a point mass. Uniform convergence of log entries on the common support allows passage to the uniform law after the limit in $n$.

**Energy.** The uniform tensor equals $3^{-3/2}$ on equal sums. Thus the number of $b+c=b'+c'$ on $B,C,B,C$ is $M^3 e^{o(n)}$. By Cauchy–Schwarz on difference counts, the additive energy of $B$ is $|B|^3e^{-o(n)}$. Reiher–Schoen, Theorem 1.1, gives $B'\subset B$ of size $Me^{-o(n)}$ with $|B'-B'|\le e^{o(n)}|B'|$. For $X\subset B'$ minimizing $K=|X-B'|/|X|$ over nonempty subsets, $|X-B'+C'|\le K|X+C'|$ by adjoining translates one at a time and using minimality on the already covered part. Taking $C'=-B'$ gives $|B'+B'|\le K^2|X|$. By Gowers–Green–Manners–Tao, Theorem 1.1, one of $e^{o(n)}$ affine spaces of dimension at most $n/2+o(n)$ contains $Me^{-o(n)}$ words of $B'$. Its $P_B$ mass is at least $e^{-o(n)}$.

### 9. The obstruction on an affine space

Let $V$ be the affine space from §8 and $r(J)$ its coordinate projection rank. By (4), $e^{-o(n)}\le P_B(V)\le3^{r(J)-|J|/2}e^{o(n)}$ uniformly in $J$. Thus $\dim V=n/2+o(n)$. The matroid union theorem for two copies of the coordinate matroid gives disjoint independent sets $A_1,A_2$ leaving $\max_J(|J|-2r(J))=o(n)$ positions uncovered. On a complement to the sum of the two projection kernels both projections are injective. Its codimension is at most $2\dim V-|A_1|-|A_2|=o(n)$. Choose coordinate bases in each set, partition into cosets and fix the remaining $o(n)$ positions. This costs $e^{o(n)}$ and leaves graphs of invertible $k\times k$ matrices $M_0$ with $k=n/2+o(n)$.

Cyclically move the restricted vector to the first leg. Translate all three words equally and split the other two over opposite graph cosets. Their sum of norm products is at most one by Cauchy–Schwarz. On a graph the remaining amplitude has the form
$$
 \mathcal B=\mathbb E_x\sum_d \ell'^{\otimes k}(d)\ell'^{\otimes k}(M_0d+t)
 f(x)g(x+d)h(x-d), \tag{7}
$$
where $x,d\in\mathbb F_3^k$ and the functions have unit $L^2$ norm for uniform measure. Recall $p_j=|\ell'_j|^2$. Put $\nu(d)=\sqrt{p^{\otimes k}(d)p^{\otimes k}(M_0d+t)}$ and $F=\sum_d\nu(d)$.

**Truncation.** With $q=1.99$ the absolute form with weight $\nu$ is at most $\|f\|_q\|g\|_q\|h\|_q$. For the one-letter weight $(0,1/2,1/2)$ and nonnegative normalized functions, the determinant estimate in §4 gives a loss of at least $\sum v_i^2/18$ where $v_i^2$ are the three variances. Centering, the perturbation costs at most $0.0015(1+\sqrt3/3)\sum v_i^2$, leaving over $0.053\sum v_i^2$. For one such function,
$$
 D_f=\mathbb E f^2\log f^2\le\mathbb E(f^2-1)^2\le2(1+\sqrt3)^2v_f^2,\qquad
 \log\|f\|_q\ge-\frac{2-q}{2q}D_f\ge-0.038v_f^2 .
$$
The last estimate is Jensen under density $f^2$. Tensorize by taking slices. For the second weight change $(x,d)$ to $(M_0x,M_0d+t)$ and translate the functions accordingly. Cauchy–Schwarz gives the bound for $\nu$. Cutting each function at $e^{ak}$ now gives
$$
 |\mathcal B|\le3e^{-ak(2/q-1)}+e^{3ak}F.
$$
Thus any sequence with $|\mathcal B|=e^{-o(k)}$ requires $F=e^{-o(k)}$ since $a>0$ is arbitrary.

**Complementary minors.** Give $X$ law $\nu/F$ and set $Y=M_0 X+t$. Their divergences $D_X,D_Y$ from $p^{\otimes k}$ sum to $-2\log F$. For any output set $S$, Laplace expansion gives columns $A$ with both complementary square minors invertible. Let $B=(M_0)_{S,A}$, $C=(M_0)_{S,A^c}$ and $p_J=p^{\otimes |J|}$. Define
$$
 L_S=\sum_b p_{A^c}(b)\sum_a\sqrt{p_A(a)p_S(Ba+Cb+t_S)}\le1.
$$
The variational lower bound at $X=(a,b)$ yields $\log L_S\ge-D_X+\tfrac12\mathbb E[\log p_S(Y_S)-\log p_A(X_A)]$. Adding its complement gives at least $-(3D_X+D_Y)/2$, hence each log is at least $3\log F$.

### 10. From small cross ranks to a strict phase loss

For independent $b,b'$ of law $p_{A^c}$, Cauchy–Schwarz in $a$ and invertibility of $B$ give
$$
 L_S^2\le\mathbb E_{b,b'}\prod_{i\in S}\kappa((C(b-b'))_i)
 \le(\zeta+(1-\zeta)\theta)^{\operatorname{rank}C},
 \qquad \kappa(u)=\sum_j\sqrt{p_jp_{j+u}},
$$
where $\zeta=\max_{u\ne0}\kappa(u)<1$ and $\theta=\max_j p_j<1$. For the second bound keep each of a maximal independent set of rows with probability $1-\zeta$. The probability that all retained rows vanish dominates the product. For any $l$ retained rows solve for $l$ pivot letters of $b$ with the other inputs and $b'$ fixed, giving probability at most $\theta^l$. Both cross ranks are therefore $o(k)$ uniformly in $S$.

**One permutation.** For coordinate projectors $D_S$, the rank of $M_0^{-1}D_SM_0-D_{A(S)}$ is $o(k)$. Products and the operation $U+V-2UV$ show that $A$ preserves intersections and symmetric differences to uniform Hamming error $o(k)$. On the Boolean cube, $f_i(S)=(-1)^{1_{i\in A(S)}}$ has multiplicativity error $e_i$ on random independent $S,T$ with $\sum_i e_i=o(k)$. When $e_i<1/4$, $\sum\widehat f_i^3=1-2e_i$ and $\sum\widehat f_i^2=1$ give a character differing on at most an $e_i$ fraction. Ignore the other $o(k)$ positions. Comparing a fixed $S$ via random $T$ and $S\triangle T$ promotes the aggregate error to $o(k)$ for every $S$.

A parity on two or more bits violates intersection preservation with probability at least $1/16$, by fixing all but two input pairs and observing a nonzero cross term over $\mathbb F_2$. Thus only $o(k)$ such parities remain. Cardinality preservation on the full set and the set of missing indices excludes all but $o(k)$ trivial characters, omissions and duplicates. After one permutation all off-block rectangles $(M_0)_{S,S^c}$ have rank $o(k)$. Choose a largest invertible minor with disjoint row and column sets $I,J$. Outside $I\cup J$ the Schur complement is diagonal by maximality. Thus $M_0$ differs from a diagonal by rank $o(k)$ in permuted coordinates. Invertibility allows only $o(k)$ zero diagonal entries. Replacing them gives $M_0=P_0+E$ for a signed permutation $P_0$ and $\operatorname{rank}E=o(k)$.

**Phase loss.** First take $E=0$ and functions bounded by one. Each coordinate has a permutation $\pi(j)=\pm j+u$. For nonidentity $\pi$, $\sum_j|\ell'_j\ell'_{\pi(j)}|<1$ by distinct probabilities. For identity use $\psi_j=(\ell'_j)^2/p_j$. Then $(\psi_1/\psi_0)^3=\exp(6i\arg(1+w/z))\ne1$ because $0<\arg(1+w/z)<\pi/12$. The third multiplicative difference with unit steps is nontrivial at 2, so the Gowers norm $\|\psi\|_{U^3}<1$.

Write $p$ as a mixture with uniform component $\beta=3p_0>0$. Condition on the remaining letters. On uniform coordinates three applications of Cauchy–Schwarz give $|\mathbb E_{x,d}f(x)g(x+d)h(x-d)\Psi(d)|\le\|\Psi\|_{U^3}$. This norm multiplies on product functions. Averaging the mixture thus costs at most $1-\beta(1-\|\psi\|_{U^3})<1$ per identity coordinate. Let $\xi<1$ be the maximum of this and the nonidentity bounds.

### 11. Closing the argument and checking its scope

For clarity, the norm used in §10 satisfies
$$
 \|\Psi\|_{U^3}^8=\mathbb E_{d,a,b,c}\Delta_a\Delta_b\Delta_c\Psi(d),
 \qquad \Delta_a\Psi(d)=\Psi(d+a)\overline{\Psi(d)}.
$$
For each of $j=0,1,-1$ average over $(x,d)\mapsto(x-jv,d+v)$, preserving $x+jd$. Cauchy–Schwarz removes the corresponding bounded function and introduces a uniform difference of two shifts. After three steps only the displayed third difference remains.

For $M_0=P_0+E$, condition on $Ed=v$ and absorb $v$ into $t$. Expand each layer indicator as an average of characters with unit phases. Each character of $d$ factors into one of $x+d$ and the inverse character of $x$, so the bounded-function estimate still holds on each layer. Summing over the possible values and restoring truncation yields
$$
 |\mathcal B|\le3e^{-ak(2/q-1)}+e^{3ak}3^{\operatorname{rank}E}\xi^k .
$$
Choose $0<3a<-\log\xi$. This contradicts the assumed subexponential amplitude in §9.

Projecting the optimizer on side $B$ onto $V$ and normalizing gives amplitude $\sqrt{\alpha_nP_B(V)}=e^{-o(n)}$ by the optimality equation. The graph reduction costs only $e^{o(n)}$, so it would supply exactly the sequence excluded above. Subject to the preceding steps, this rules out failure of (1). The binary tests and §1 then give the claimed separation. The argument concerns two different inputs. For repeated copies of one state, $e(\rho^{\otimes m})=me(\rho)$ follows directly from regularization.

## Verification

AI tools were used extensively in developing the argument and preparing this English account. The internal audit shares the two-copy and tree estimates with the original derivation. It gives a direct entropy comparison in §1 and uses even powers of a Hermitian operator in §5. It does not provide independent verification of the full claim. No Lean proof is supplied.

Double-precision checks during preparation gave $\|(3\rho)^2-3\rho\|_2<10^{-14}$, three eigenvalues of $\rho$ equal to $1/3$ to numerical precision and marginal errors below $10^{-14}$. Both the diagonalization of $W_{1,2}$ and the transformed tensor formula in §6 had residuals below $10^{-14}$. The largest nontrivial squared Weyl expectation was approximately $0.2500006830$ on $L$. The appendix contains the complete check. These checks address conventions only. No numerical value of the uniform exponent is claimed.

## Dead ends

Strict inequalities for individual block lengths allow equality of the limiting exponential rates. Also, taking a logarithm through the limiting line distribution would encounter zero probabilities. The coset estimate in §6 avoids this exchange of limits.

## References

- [Agentic Information Theory, problem statement](https://www.gokhanmergen.com/agentic-information-theory/problems/regularized-relative-entropy-entanglement-additivity.html) and [project manuscript, §§III and VII](https://github.com/gokhanmergen/agentic-information-theory/blob/main/paper/regularized-ree-additivity-bounds/main.tex).
- Prior attempts and review in the same repository — [2026-12-12-codex-new-r1-b.md](https://github.com/gokhanmergen/agentic-information-theory/blob/main/attempts/regularized-relative-entropy-entanglement-additivity/2026-12-12-codex-new-r1-b.md), [2026-12-12-claude-opus-5-5-peeling-certificates.md](https://github.com/gokhanmergen/agentic-information-theory/blob/main/attempts/regularized-relative-entropy-entanglement-additivity/2026-12-12-claude-opus-5-5-peeling-certificates.md), [2026-12-12-gemini.md](https://github.com/gokhanmergen/agentic-information-theory/blob/main/attempts/regularized-relative-entropy-entanglement-additivity/2026-12-12-gemini.md), [2026-12-15-gemini-referee.md](https://github.com/gokhanmergen/agentic-information-theory/blob/main/attempts/regularized-relative-entropy-entanglement-additivity/2026-12-15-gemini-referee.md).
- C. Reiher and T. Schoen, [Note on the Theorem of Balog, Szemerédi, and Gowers](https://arxiv.org/abs/2308.10245), Thm. 1.1.
- W. T. Gowers, B. Green, F. Manners and T. Tao, [Marton's Conjecture in abelian groups with bounded torsion](https://arxiv.org/abs/2404.02244), Thm. 1.1.
- J. Edmonds, *Minimum partition of a matroid into independent subsets*, J. Res. Natl. Bur. Standards B **69B** (1965), 67–72.


### Appendix. Reproducing the single-copy checks

Run the following Python 3 code with NumPy and assertions enabled. It tests the state and the four nontrivial Weyl lines at the fixed parameter in the summary. It does not optimize over many copies.

```python
import numpy as np

z = 0.001 * np.exp(1j * np.pi / 12)
w = np.exp(2j * np.pi / 3)
ell = np.array([z, 1, -1]) / np.sqrt(2 + abs(z)**2)

def tensor(coeff):
    T = np.zeros((3, 3, 3), complex)
    for j, d in np.ndindex(3, 3):
        T[j, (j+d)%3, (j-d)%3] = coeff[d] / np.sqrt(3)
    return T

def W(u, v):
    phases = [w**((v*(j+2*u))%3) for j in range(3)]
    return np.roll(np.diag(phases), u, axis=0)

T = tensor(ell)
A = T.reshape(3, 9)
rho = A.T @ A.conj()
P = 3 * rho
tol = 1e-14
assert np.linalg.norm(P @ P - P) < tol
expected = np.array([0.0]*6 + [1/3]*3)
assert np.max(abs(np.linalg.eigvalsh(rho) - expected)) < tol
for i in range(3):
    A = np.moveaxis(T, i, 0).reshape(3, 9)
    assert np.linalg.norm(A @ A.conj().T - np.eye(3)/3) < tol

U = np.array([[w**(a*j-j*j) for j in range(3)]
              for a in range(3)]) / np.sqrt(3)
assert np.linalg.norm(U @ W(1,2) - np.diag([1,w,w**2]) @ U) < tol
rotated = np.einsum("aj,bk,cl,jkl->abc", U, U, U, T)
coeff = np.array([z, z+1-w**2, z-1+w**2]) / np.sqrt(3*(2+abs(z)**2))
assert np.linalg.norm(rotated - tensor(coeff)) < tol
assert np.linalg.norm(abs(coeff)**2 - [0,0.5,0.5], 1) < 0.0015

for u, v in [(0,1), (1,0), (1,1), (1,2)]:
    gamma = ell.conj() @ W(u, 2*v) @ ell
    pair = np.trace(rho @ np.kron(W(u,v), W(-u,-v)))
    assert abs(pair - gamma) < tol
    print((u, v), format(abs(gamma)**2, ".12f"))
```

The four lines of output give the Weyl label and squared modulus.

```text
(0, 1) 0.249999250001
(1, 0) 0.249999816987
(1, 1) 0.250000250000
(1, 2) 0.250000683012
```
