# Normal Subgroups and Homomorphisms

## Normal subgroups {#normal-subgroups}

Recall (previous topics): for $H \le G$, the left cosets $aH$ partition $G$, and for finite $G$ there are $[G:H] = |G|/|H|$ of them (Lagrange).

A subgroup $H$ of $G$ is **normal**, written $H \trianglelefteq G$ (or $H \lhd G$), if

$$gHg^{-1} \subseteq H \quad\text{for every } g \in G,$$

that is, $ghg^{-1} \in H$ for all $g \in G$, $h \in H$.

:::keyfacts
For a subgroup $H$ of $G$, the following are **equivalent**:
- $gHg^{-1} \subseteq H$ for all $g \in G$;
- $gHg^{-1} = H$ for all $g \in G$;
- $gH = Hg$ for all $g \in G$ (every left coset is a right coset);
- the product of two right cosets is a right coset: $(Ha)(Hb) = Hab$;
- $H$ is a union of conjugacy classes of $G$.
:::

**Why the first two agree.** Apply $gHg^{-1} \subseteq H$ with $g^{-1}$ in place of $g$: $g^{-1}Hg \subseteq H$, so $H \subseteq gHg^{-1}$. Then $gHg^{-1} = H$ gives $gH = Hg$ on multiplying by $g$ on the right.

**How to test normality.** Check $ghg^{-1} \in H$ only for $g$ in a generating set of $G$ and $h$ in a generating set of $H$. In $S_n$, conjugation relabels a cycle:

$$\sigma\,(a_1\ a_2\ \cdots\ a_k)\,\sigma^{-1} = (\sigma(a_1)\ \sigma(a_2)\ \cdots\ \sigma(a_k)),$$

so a conjugate of a permutation has the **same cycle type**.

:::caution
$gH = Hg$ is an equality of **sets**. It does **not** say $gh = hg$ for each $h$. Normal does not mean "every element of $H$ commutes with every element of $G$" (that describes subgroups of the centre). In $S_3$, $A_3 = \{e, (1\,2\,3), (1\,3\,2)\}$ is normal, yet $(1\,2)(1\,2\,3) = (2\,3) \ne (1\,3) = (1\,2\,3)(1\,2)$.
:::

Simple facts:
- $\{e\}$ and $G$ are always normal. A group with no other normal subgroups is **simple** (e.g. $\Z_p$, $p$ prime).
- An intersection of normal subgroups is normal.
- If $H \trianglelefteq G$ and $K \le G$, then $HK$ is a subgroup of $G$. If both are normal, so is $HK$.
- If $H$ is the **only** subgroup of $G$ of its order, then $H \trianglelefteq G$, since $gHg^{-1}$ is a subgroup of the same order.

## Standard examples and non-examples {#normal-examples}

**Every subgroup of an abelian group is normal**: $ghg^{-1} = h$.

**Every subgroup of index 2 is normal.** If $[G:H] = 2$, the two left cosets are $H$ and $G \setminus H$, and so are the two right cosets. Hence $gH = Hg$ for all $g$. Consequences:
- $A_n \trianglelefteq S_n$ ($n \ge 2$), since $[S_n : A_n] = 2$.
- The rotation subgroup of order $n$ is normal in the dihedral group $D_n$ of order $2n$.
- For $[G:H] = 2$: $g^2 \in H$ for every $g \in G$.

**The centre** $Z(G) = \{z \in G : zg = gz\ \forall g\}$ is normal, and so is **every subgroup of $Z(G)$**: $gzg^{-1} = z$.

**$SL(n, \R) \trianglelefteq GL(n, \R)$**, because $\det(ABA^{-1}) = \det B = 1$.

| Subgroup | Group | Normal? | Reason |
|:---|:---|:---|:---|
| $A_3$ | $S_3$ | yes | index 2 |
| $\langle (1\,2)\rangle = \{e, (1\,2)\}$ | $S_3$ | **no** | $(1\,3)(1\,2)(1\,3)^{-1} = (2\,3)$ |
| $V_4 = \{e, (1\,2)(3\,4), (1\,3)(2\,4), (1\,4)(2\,3)\}$ | $S_4$, $A_4$ | yes | union of conjugacy classes |
| $\langle (1\,2\,3\,4)\rangle$ | $S_4$ | **no** | conjugate $(1\,3\,2\,4)$ is not in it |
| $\langle r \rangle$ (rotations) | $D_n$ | yes | index 2 |
| $\langle s \rangle$ (one reflection) | $D_n$, $n \ge 3$ | **no** | $rsr^{-1} = r^2 s \ne s$ |
| any subgroup | $\Z_n$, $\Z$, $\R$ | yes | abelian |

The normal subgroups of $S_3$ are exactly $\{e\}$, $A_3$ and $S_3$. The three subgroups of order 2 are conjugate to each other, so none is normal.

:::caution
**Normality is not transitive.** $K = \{e, (1\,2)(3\,4)\}$ is normal in $V_4$ (which is abelian), and $V_4 \trianglelefteq A_4$. But $K$ is **not** normal in $A_4$:
$$(1\,2\,3)\,(1\,2)(3\,4)\,(1\,2\,3)^{-1} = (2\,3)(1\,4) \notin K.$$
:::

:::exam-tip
A non-abelian group in which **every** subgroup is normal exists: the quaternion group $Q_8$. So "all subgroups normal $\Rightarrow$ abelian" is false. The converse (abelian $\Rightarrow$ all subgroups normal) is true.
:::

## Quotient groups {#quotient-groups}

Let $H \trianglelefteq G$. The set of cosets

$$G/H = \{aH : a \in G\}$$

is a group under $(aH)(bH) = abH$. The identity is $H = eH$, and $(aH)^{-1} = a^{-1}H$. This is the **quotient** (or factor) **group**.

**Why normality is needed.** The product must not depend on the chosen representatives. If $aH = a'H$ and $bH = b'H$, write $a' = ah_1$, $b' = bh_2$. Then
$$a'b' = a h_1 b h_2 = ab\,(b^{-1}h_1 b)\,h_2,$$
and $b^{-1}h_1 b \in H$ exactly because $H$ is normal. In fact, the coset multiplication is well defined **if and only if** $H \trianglelefteq G$.

**Order.** For finite $G$,
$$|G/H| = [G:H] = \frac{|G|}{|H|}.$$

**Order of an element.** The order of $aH$ in $G/H$ is the least $k \ge 1$ with $a^k \in H$. It divides $o(a)$, and can be smaller.

**Example.** In $\Z_{18}$, $H = \langle 6\rangle = \{0, 6, 12\}$. Then $|\Z_{18}/H| = 6$. For $14 + H$: $k \cdot 14 \in H$ means $6 \mid 14k$, i.e. $3 \mid k$. So $o(14 + H) = 3$, though $14$ has order $9$ in $\Z_{18}$.

**Inherited properties.**
- A quotient of an abelian group is abelian: $aHbH = abH = baH = bHaH$.
- A quotient of a cyclic group $\langle a\rangle$ is cyclic, generated by $aH$.
- $\Z/n\Z \cong \Z_n$, and $\R/\Z$ is isomorphic to the circle group $\{z \in \C : |z| = 1\}$.

:::keyfacts
- **$G/Z(G)$ cyclic $\Rightarrow$ $G$ abelian.** If $G/Z = \langle gZ\rangle$, every element is $g^i z$ with $z \in Z$, and any two such elements commute.
- Hence for non-abelian $G$, $G/Z(G)$ is never cyclic, so $[G : Z(G)]$ is never prime (or 1).
- Example: a non-abelian group of order $8$ ($D_4$ or $Q_8$) has $|Z(G)| = 2$. Order $4$ or $8$ would make $G/Z$ cyclic, and $|Z| = 1$ is impossible for a group of order $p^3$ (a $p$-group has a non-trivial centre).
:::

:::caution
$H$ abelian and $G/H$ abelian do **not** make $G$ abelian: $A_3 \cong \Z_3$ and $S_3/A_3 \cong \Z_2$ are both abelian, but $S_3$ is not.
:::

## Homomorphisms {#homomorphisms}

A map $f : G \to G'$ between groups is a **homomorphism** if

$$f(ab) = f(a)\,f(b) \quad\text{for all } a, b \in G,$$

with each side computed in its own group (e.g. $f(a + b) = f(a)f(b)$ from $(\R, +)$ to $(\R^+, \cdot)$).

| Name | Extra condition |
|:---|:---|
| monomorphism | $f$ one-one |
| epimorphism | $f$ onto |
| isomorphism ($G \cong G'$) | $f$ one-one and onto |
| endomorphism | $G' = G$ |
| automorphism | isomorphism of $G$ onto itself |

**Basic properties.** For a homomorphism $f$:
- $f(e) = e'$: from $f(e) = f(ee) = f(e)f(e)$, cancel.
- $f(a^{-1}) = f(a)^{-1}$, and $f(a^n) = f(a)^n$ for every integer $n$.
- If $o(a) = n$ is finite, then **$o(f(a))$ divides $o(a)$**, since $f(a)^n = f(a^n) = e'$. If $f$ is one-one, $o(f(a)) = o(a)$.
- $f(G)$ is a subgroup of $G'$; the image of a subgroup is a subgroup, and the preimage of a (normal) subgroup is a (normal) subgroup.
- If $G$ is abelian (or cyclic, generated by $a$), then $f(G)$ is abelian (or cyclic, generated by $f(a)$). The converse fails.

**Standard examples.**

| Homomorphism | Kernel | Image |
|:---|:---|:---|
| $\det : GL(n, \R) \to (\R^*, \cdot)$ | $SL(n, \R)$ | $\R^*$ (onto) |
| $\exp : (\R, +) \to (\R^+, \cdot)$ | $\{0\}$ | $\R^+$: an isomorphism, inverse $\ln$ |
| $\operatorname{sgn} : S_n \to (\{\pm1\}, \cdot)$, $n \ge 2$ | $A_n$ | $\{\pm 1\}$ |
| $\Z \to \Z_n$, $k \mapsto k \bmod n$ | $n\Z$ | $\Z_n$ |
| $z \mapsto \lvert z\rvert$, $\C^* \to \R^*$ | circle $\lvert z\rvert = 1$ | $\R^+$ |
| $x \mapsto e^{2\pi i x}$, $(\R, +) \to \C^*$ | $\Z$ | circle group |
| $x \mapsto gxg^{-1}$ (inner automorphism) | $\{e\}$ | $G$ |

:::caution
"Homomorphism" needs the operations stated. $x \mapsto 2x$ is a homomorphism (indeed an isomorphism onto $2\Z$) of $(\Z, +)$, but $x \mapsto x + 1$ is not, since it moves the identity. On $(\R^*, \cdot)$, $x \mapsto x^2$ is a homomorphism but $x \mapsto 2x$ is not.
:::

:::exam-tip
To rule out a homomorphism or an isomorphism fast, compare an invariant: order of the group, abelian or not, cyclic or not, number of elements of each order. $(\Q, +) \not\cong (\Z, +)$ because $\Q$ is not cyclic; $\Z_4 \not\cong V_4$ because $V_4$ has no element of order 4.
:::

## Kernel and image {#kernel}

The **kernel** of a homomorphism $f : G \to G'$ is

$$\ker f = \{a \in G : f(a) = e'\}.$$

:::keyfacts
- $\ker f$ is a **normal subgroup** of $G$: if $k \in \ker f$, then $f(gkg^{-1}) = f(g)\,e'\,f(g)^{-1} = e'$.
- $f(a) = f(b) \iff a^{-1}b \in \ker f \iff a\ker f = b \ker f$. Each fibre $f^{-1}(y)$ is a coset of $\ker f$.
- **$f$ is one-one if and only if $\ker f = \{e\}$.**
- For finite $G$: $|f(G)| = [G : \ker f] = |G| / |\ker f|$. So $|f(G)|$ divides both $|G|$ and $|G'|$.
:::

**Every normal subgroup is a kernel.** For $H \trianglelefteq G$, the **natural map** $\pi : G \to G/H$, $\pi(a) = aH$, is an onto homomorphism with $\ker \pi = H$. So "normal subgroup" and "kernel of a homomorphism" are the same idea.

**Example.** $f : \Z_{12} \to \Z_{12}$, $f(x) = 4x$. Then
$$\ker f = \{x : 4x \equiv 0 \pmod{12}\} = \{0, 3, 6, 9\}, \qquad f(\Z_{12}) = \{0, 4, 8\},$$
and indeed $4 \cdot 3 = 12$.

**Example.** $f : \Z \to \Z$, $f(x) = 2x$ has kernel $\{0\}$, so it is a monomorphism; but $1 \notin f(\Z)$, so it is not onto and not an automorphism of $\Z$.

**Using divisibility.** An onto homomorphism $G \to G'$ forces $|G'|$ to divide $|G|$. A homomorphism from a group of order $m$ into a group of order $n$ with $\gcd(m, n) = 1$ is trivial, since $|f(G)|$ divides both. For example, every homomorphism $\Z_7 \to \Z_{10}$ or $\Z_5 \to S_3$ is trivial.

:::caution
The image of a normal subgroup need not be normal in $G'$ unless $f$ is onto. Also, a one-one map is a monomorphism only if it is a homomorphism first: always check $f(ab) = f(a)f(b)$ before using the kernel test.
:::

## The fundamental theorem and cyclic groups {#isomorphism-theorem}

:::keyfacts
**Fundamental (first isomorphism) theorem.** If $f : G \to G'$ is a homomorphism, then
$$G/\ker f \;\cong\; f(G),$$
via $\phi(a\ker f) = f(a)$. In particular, if $f$ is onto, $G/\ker f \cong G'$.
:::

**Proof idea.** Let $K = \ker f$. Then $aK = bK \iff a^{-1}b \in K \iff f(a) = f(b)$. Read left to right, $\phi$ is well defined; read right to left, $\phi$ is one-one. It is onto $f(G)$ and $\phi(aK\,bK) = f(ab) = f(a)f(b)$.

**How to use it.** To identify $G/H$, find an onto homomorphism from $G$ whose kernel is $H$.

| Homomorphism | Conclusion |
|:---|:---|
| $\det$ on $GL(n, \R)$ | $GL(n, \R)/SL(n, \R) \cong \R^*$ |
| $\operatorname{sgn}$ on $S_n$ | $S_n / A_n \cong \{\pm 1\} \cong \Z_2$ |
| $k \mapsto k \bmod n$ | $\Z / n\Z \cong \Z_n$ |
| $z \mapsto \lvert z\rvert$ on $\C^*$ | $\C^* / \{\lvert z\rvert = 1\} \cong (\R^+, \cdot)$ |
| $(a, b) \mapsto a - b$ on $\Z \times \Z$ | $(\Z \times \Z)/\langle (1, 1)\rangle \cong \Z$ |

**Classification of cyclic groups.** Let $G = \langle a \rangle$ and define $f : (\Z, +) \to G$ by $f(k) = a^k$. It is an onto homomorphism, and $\ker f$ is a subgroup of $\Z$, so $\ker f = n\Z$ for some $n \ge 0$.
- If $a$ has infinite order, $\ker f = \{0\}$ and $G \cong (\Z, +)$.
- If $o(a) = n$, $\ker f = n\Z$ and $G \cong \Z/n\Z \cong \Z_n$.

:::keyfacts
- Every **infinite cyclic** group is isomorphic to $(\Z, +)$; e.g. $(2\Z, +)$ and $\{2^k : k \in \Z\}$ under multiplication.
- Every **finite cyclic group of order $n$** is isomorphic to $(\Z_n, +)$; e.g. the $n$th roots of unity.
- Two cyclic groups are isomorphic **iff they have the same order**.
- A group of prime order $p$ is cyclic (Lagrange), hence $\cong \Z_p$.
:::

:::caution
$(\Q, +)$ and $(\R, +)$ are infinite but **not** cyclic, so they are not isomorphic to $\Z$. $(\R, +) \cong (\R^+, \cdot)$ through $\exp$, but $(\R, +) \not\cong (\R^*, \cdot)$: $\R^*$ has the element $-1$ of order 2, and $\R$ has none.
:::

## Counting homomorphisms and automorphisms {#counting-homomorphisms}

**A homomorphism from a cyclic group is fixed by the image of a generator.** If $G = \langle a\rangle$ has order $m$, then $f(a^k) = b^k$ where $b = f(a)$, and $b$ may be **any** element of $G'$ with $b^m = e'$, i.e. with $o(b) \mid m$.

So the number of homomorphisms $\Z_m \to G'$ equals the number of elements of $G'$ whose order divides $m$.

:::keyfacts
- $\#\operatorname{Hom}(\Z_m, \Z_n) = \gcd(m, n)$. The allowed images of $1$ are the $k \in \Z_n$ with $mk \equiv 0 \pmod n$, i.e. the multiples of $n/\gcd(m, n)$.
- **Onto** homomorphisms $\Z_m \to \Z_n$ exist iff $n \mid m$, and then there are $\varphi(n)$ of them ($f(1)$ must be a generator of $\Z_n$).
- $\#\operatorname{Hom}(\Z, G') = |G'|$: $f(1)$ can be anything.
- $\#\operatorname{Hom}(\Z_n, \Z) = 1$: $\Z$ has no non-zero element of finite order.
- $\operatorname{Aut}(\Z) = \{x \mapsto x,\ x \mapsto -x\} \cong \Z_2$.
:::

**Example.** Homomorphisms $\Z_{12} \to \Z_{18}$: $\gcd(12, 18) = 6$; the images of $1$ are $0, 3, 6, 9, 12, 15$ (the multiples of $18/6 = 3$).

**Example.** Homomorphisms $\Z_6 \to S_3$: every element of $S_3$ has order 1, 2 or 3, all dividing 6, so there are **6**. Homomorphisms $\Z_5 \to S_3$: only $e$ has order dividing 5, so just **1**.

**Homomorphisms from $S_3$.** The kernel is normal, so it is $\{e\}$, $A_3$ or $S_3$, and the image has order 6, 2 or 1. Into an abelian group the kernel must contain $A_3$ (the image of $S_3$ is then a quotient of $S_3/A_3 \cong \Z_2$). So:
- $\#\operatorname{Hom}(S_3, \Z_n)$ = number of elements of order dividing 2 in $\Z_n$, i.e. $\gcd(2, n)$;
- there is **no** homomorphism from $S_3$ onto $\Z_3$ (it would need a normal subgroup of order 2).

**Automorphisms of $\Z_n$.** An automorphism sends the generator $1$ to a generator $k$, $\gcd(k, n) = 1$, and is then $x \mapsto kx$. The map $f_k \mapsto k$ gives

$$\operatorname{Aut}(\Z_n) \cong U(n) = \{k : 1 \le k < n,\ \gcd(k, n) = 1\}\ \text{(multiplication mod } n), \qquad |\operatorname{Aut}(\Z_n)| = \varphi(n).$$

| $n$ | $\varphi(n)$ | $\operatorname{Aut}(\Z_n) \cong U(n)$ |
|:---|:---|:---|
| $5$ | $4$ | $\Z_4$ (2 is a generator mod 5) |
| $8$ | $4$ | $V_4 \cong \Z_2 \times \Z_2$ ($3^2 = 5^2 = 7^2 = 1$) |
| $10$ | $4$ | $\Z_4$ (3 is a generator mod 10) |
| $12$ | $4$ | $V_4$ ($5^2 = 7^2 = 11^2 = 1$) |

$\operatorname{Aut}(\Z_p) \cong \Z_{p-1}$ for a prime $p$, but $\operatorname{Aut}(\Z_n)$ need not be cyclic.

:::exam-tip
For **inner automorphisms**, $\operatorname{Inn}(G) \cong G/Z(G)$ (first isomorphism theorem applied to $g \mapsto (x \mapsto gxg^{-1})$). For abelian $G$ the only inner automorphism is the identity.
:::

## Quick checks and traps {#exam-tips}

- **Normal test:** $ghg^{-1} \in H$; in $S_n$, conjugates have the same cycle type. $\langle (1\,2)\rangle$ is not normal in $S_3$; $A_n$ is normal in $S_n$ (index 2).
- **Index 2 $\Rightarrow$ normal.** Abelian $\Rightarrow$ every subgroup normal. Centre is normal. Normality is **not** transitive.
- **Quotient order:** $|G/H| = |G|/|H|$; the order of $aH$ is the least $k$ with $a^k \in H$.
- **$G/Z(G)$ cyclic $\Rightarrow$ $G$ abelian.** A non-abelian group of order 8 has a centre of order 2.
- **Homomorphism basics:** $f(e) = e'$, $f(a^{-1}) = f(a)^{-1}$, $o(f(a)) \mid o(a)$.
- **Kernel:** always normal; trivial kernel $\iff$ one-one; $|G| = |\ker f|\cdot|f(G)|$.
- **Fundamental theorem:** $G/\ker f \cong f(G)$. Infinite cyclic $\cong \Z$; cyclic of order $n$ $\cong \Z_n$.
- **Counting:** $\#\operatorname{Hom}(\Z_m, \Z_n) = \gcd(m, n)$; onto ones: $\varphi(n)$ if $n \mid m$, else none; $\#\operatorname{Hom}(\Z, \Z_n) = n$; $|\operatorname{Aut}(\Z_n)| = \varphi(n)$; $\operatorname{Aut}(\Z_8)$ is not cyclic.
- **Trap:** "normal" means $gH = Hg$ as sets, not $gh = hg$ elementwise.
