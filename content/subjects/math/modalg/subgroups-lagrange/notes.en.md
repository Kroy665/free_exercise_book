# Subgroups, Cosets and Lagrange's Theorem

## Subgroups {#subgroups}

A nonempty subset $H$ of a group $(G, \cdot)$ is a **subgroup**, written $H \le G$, if $H$ is itself a group under the operation of $G$ restricted to $H$.

- $\{e\}$ and $G$ are the **trivial** subgroups; a subgroup $H \ne G$ is **proper**.
- The identity of $H$ is the identity $e$ of $G$: if $f \in H$ with $ff = f$, cancel in $G$ to get $f = e$.
- The inverse of $a$ in $H$ is its inverse $a^{-1}$ in $G$ (inverses are unique in $G$).
- Subgroup is transitive: $H \le K \le G \Rightarrow H \le G$.

**Standard examples.**

| Group | Subgroups worth knowing |
|:---|:---|
| $(\Z, +)$ | $n\Z = \{nk : k \in \Z\}$ for $n \ge 0$ |
| $(\Q, +) \le (\R, +) \le (\C, +)$ | each is a subgroup of the next |
| $(\R^*, \cdot)$ | $\R^+$, $\{1, -1\}$, $\Q^*$ |
| $(\C^*, \cdot)$ | the circle $\{z : \lvert z\rvert = 1\}$; the $n$th roots of unity $\mu_n$ |
| $GL_2(\R)$ (invertible matrices) | $SL_2(\R) = \{A : \det A = 1\}$; invertible diagonal matrices; $\{I, -I\}$ |
| $\Z_n$ under $+$ mod $n$ | $\langle d\rangle$ for each divisor $d$ of $n$ |

For $a \in G$, the **cyclic subgroup** $\langle a\rangle = \{a^k : k \in \Z\}$ is the smallest subgroup containing $a$, and $\lvert\langle a\rangle\rvert = o(a)$. Cyclic groups are studied in detail in a later topic.

Two small groups used throughout:

- **Klein four-group** $V_4 = \{e, a, b, c\}$ with $a^2 = b^2 = c^2 = e$ and $ab = c$. Its subgroups are $\{e\}$, $\{e, a\}$, $\{e, b\}$, $\{e, c\}$ and $V_4$: five in all.
- **Quaternion group** $Q_8 = \{\pm1, \pm i, \pm j, \pm k\}$ with $i^2 = j^2 = k^2 = ijk = -1$. Its subgroups are $\{1\}$, $\{\pm1\}$, $\langle i\rangle$, $\langle j\rangle$, $\langle k\rangle$ (each of order 4) and $Q_8$: six in all.

:::caution
A subset can be a group under a **different** operation without being a subgroup. $\R^+$ is a group under multiplication but is not a subgroup of $(\R, +)$. Also $\Z_3$ is not a subgroup of $\Z_6$: the operations ($+$ mod 3 and $+$ mod 6) differ. The subgroup of $\Z_6$ of order 3 is $\{0, 2, 4\}$.
:::

:::exam-tip
Every subgroup contains $e$. A subset that misses the identity (the odd integers in $\Z$, the matrices with determinant 2) is ruled out at once.
:::

## Subgroup tests {#subgroup-tests}

Checking all the group axioms is never needed: associativity is inherited from $G$.

:::keyfacts
- **One-step test.** A nonempty $H \subseteq G$ is a subgroup $\iff$ $ab^{-1} \in H$ for all $a, b \in H$.
- **Two-step test.** A nonempty $H \subseteq G$ is a subgroup $\iff$ (i) $ab \in H$ and (ii) $a^{-1} \in H$ for all $a, b \in H$.
- **Finite test.** A nonempty **finite** $H \subseteq G$ is a subgroup $\iff$ $ab \in H$ for all $a, b \in H$.
:::

In additive notation the one-step condition reads $a - b \in H$.

**Proof of the one-step test.** Pick $a \in H$; then $e = aa^{-1} \in H$. Next $b^{-1} = eb^{-1} \in H$. Finally $ab = a(b^{-1})^{-1} \in H$.

**Proof of the finite test.** For $a \in H$, the powers $a, a^2, a^3, \dots$ all lie in the finite set $H$, so $a^i = a^j$ for some $i < j$. Then $a^{j-i} = e$, and $a^{-1} = a^{j-i-1} \in H$ (read $a^0$ as $e$). Now the two-step test applies.

**Worked examples.**

- $n\Z \le \Z$: $nk - nl = n(k - l) \in n\Z$.
- $SL_2(\R) \le GL_2(\R)$: $\det(AB^{-1}) = \det A / \det B = 1$.
- $\mu_n \le \C^*$: if $z^n = w^n = 1$, then $(zw^{-1})^n = 1$.
- $\{A \in GL_2(\R) : \det A = 2\}$ is not a subgroup: it does not contain $I$, and it is not closed.

:::caution
The finite test **fails for infinite subsets**. $\N = \{1, 2, 3, \dots\}$ is nonempty and closed under $+$, but it is not a subgroup of $(\Z, +)$: it has no identity and no inverses. Closure alone suffices only when $H$ is finite.
:::

:::exam-tip
In a finite group, to show $H$ is a subgroup, just check closure. For example, $\{0, 4, 8\}$ is closed under addition mod 12, so it is a subgroup of $\Z_{12}$. $\{0, 4, 6, 8\}$ is not, because $4 + 6 = 10$.
:::

## Centre, centraliser and normaliser {#centre-normaliser}

Three subgroups that every group carries. Each is proved a subgroup by the one-step test.

| Name | Definition | Remark |
|:---|:---|:---|
| Centre $Z(G)$ | $\{z \in G : zg = gz \text{ for all } g \in G\}$ | $Z(G) = G \iff G$ is abelian |
| Centraliser $C(a)$ | $\{g \in G : ga = ag\}$ | $\langle a\rangle \le C(a)$; $Z(G) = \bigcap_{a} C(a)$ |
| Normaliser $N(H)$ | $\{g \in G : gHg^{-1} = H\}$, for $H \le G$ | $H \le N(H) \le G$ |

**Why $Z(G)$ is a subgroup.** Clearly $e \in Z(G)$. If $z \in Z(G)$, multiply $zg = gz$ on both sides by $z^{-1}$ to get $gz^{-1} = z^{-1}g$. Closure under products is direct. So by the two-step test $Z(G) \le G$.

**Standard centres.**

- $Z(S_3) = \{e\}$. No non-identity permutation of $\{1, 2, 3\}$ commutes with all others. In fact $Z(S_n) = \{e\}$ for $n \ge 3$.
- $Z(Q_8) = \{1, -1\}$.
- $Z(GL_2(\R)) = \{\lambda I : \lambda \ne 0\}$, the nonzero scalar matrices. A matrix commuting with $E_{12}$ and $E_{21}$ must be scalar.

**Centraliser examples.**

- In $Q_8$: $C(i) = \{\pm1, \pm i\}$, of order 4, since $j$ and $k$ anticommute with $i$.
- In $S_3$: $C((1\,2)) = \{e, (1\,2)\}$ and $C((1\,2\,3)) = \{e, (1\,2\,3), (1\,3\,2)\}$.

**Normaliser examples in $S_3$.**

- For $H = \{e, (1\,2)\}$, $N(H) = H$: conjugating $(1\,2)$ by $(1\,3)$ gives $(2\,3) \notin H$.
- For $A_3 = \{e, (1\,2\,3), (1\,3\,2)\}$, $N(A_3) = S_3$.

A subgroup with $N(H) = G$ is a **normal** subgroup; these are studied in a later topic.

:::caution
$C(a)$ is defined for an element; $N(H)$ is defined for a subgroup. $gHg^{-1} = H$ does **not** require $ghg^{-1} = h$ for each $h$; it only requires the set to be carried onto itself. So the centraliser $C(H) = \{g : gh = hg \text{ for all } h \in H\}$ satisfies $C(H) \le N(H)$, often strictly.
:::

## Intersection, union and the product HK {#intersection-union}

**Intersection.** If $H, K \le G$, then $H \cap K \le G$. More generally, the intersection of any family of subgroups is a subgroup. Proof: $e$ lies in each, and if $a, b$ lie in every member, so does $ab^{-1}$. In $\Z$:
$$m\Z \cap n\Z = \operatorname{lcm}(m, n)\,\Z, \qquad \text{e.g. } 4\Z \cap 6\Z = 12\Z.$$

**Union.** $H \cup K$ is a subgroup $\iff H \subseteq K$ or $K \subseteq H$.

*Proof of $\Rightarrow$.* Suppose neither contains the other. Pick $h \in H \setminus K$ and $k \in K \setminus H$. If $hk \in H$, then $k = h^{-1}(hk) \in H$, which is false. If $hk \in K$, then $h \in K$, which is also false. So $hk \notin H \cup K$.

- $2\Z \cup 3\Z$ is not a subgroup: $2 + 3 = 5$ lies in neither.
- $4\Z \cup 8\Z = 4\Z$ is a subgroup, because $8\Z \subseteq 4\Z$.

**Corollary.** A group is **never the union of two proper subgroups**. If $G = H \cup K$, then $H \cup K$ is a subgroup, so one contains the other, and $G$ equals the larger one, which is not proper.

But **three** proper subgroups can cover a group. In $V_4$:
$$V_4 = \{e, a\} \cup \{e, b\} \cup \{e, c\}.$$

**The product $HK$.** Define $HK = \{hk : h \in H, k \in K\}$.

:::keyfacts
- $HK \le G \iff HK = KH$ (as sets; not elementwise).
- If $H$ and $K$ are finite, $\displaystyle \lvert HK\rvert = \frac{\lvert H\rvert\,\lvert K\rvert}{\lvert H \cap K\rvert}$, whether or not $HK$ is a subgroup.
- If $G$ is abelian, $HK$ is always a subgroup. In $\Z$: $m\Z + n\Z = \gcd(m, n)\,\Z$.
:::

**Why the count holds.** $hk = h'k'$ exactly when $h' = ht$, $k' = t^{-1}k$ for some $t \in H \cap K$. So each element of $HK$ is written in exactly $\lvert H \cap K\rvert$ ways.

**Example in $S_3$.** Take $H = \{e, (1\,2)\}$ and $K = \{e, (1\,3)\}$. Then $H \cap K = \{e\}$, so $\lvert HK\rvert = 2\cdot 2/1 = 4$. Since 4 does not divide 6, $HK$ is **not** a subgroup. With $K = A_3$ instead, $\lvert HK\rvert = 2\cdot 3/1 = 6$, so $HK = S_3$.

:::exam-tip
To show $HK$ is not a subgroup, compute $\lvert HK\rvert$ and check whether it divides $\lvert G\rvert$ (Lagrange). Two distinct subgroups of prime order $p$ meet in $\{e\}$, so their product has $p^2$ elements.
:::

## Cosets and index {#cosets}

Let $H \le G$ and $a \in G$.

- **Left coset:** $aH = \{ah : h \in H\}$. **Right coset:** $Ha = \{ha : h \in H\}$.
- In additive notation the coset is $a + H$. The cosets of $3\Z$ in $\Z$ are $3\Z$, $1 + 3\Z$ and $2 + 3\Z$: the residue classes mod 3.

:::keyfacts
For $H \le G$ and $a, b \in G$:
- $aH = H \iff a \in H$.
- $aH = bH \iff a^{-1}b \in H \iff b \in aH$.
- $Ha = Hb \iff ab^{-1} \in H$.
- Any two left cosets are either **equal or disjoint**.
- $\lvert aH\rvert = \lvert H\rvert$, via the bijection $h \mapsto ah$.
:::

The relation $a \sim b \iff a^{-1}b \in H$ is an equivalence relation, and its classes are the left cosets. So **the left cosets partition $G$**, and so do the right cosets.

**Index.** The **index** $[G : H]$ is the number of distinct left cosets of $H$ in $G$. It equals the number of right cosets, because $aH \mapsto Ha^{-1}$ is a well-defined bijection between them. (The map $aH \mapsto Ha$ is **not** well defined in general.)

- $[\Z : n\Z] = n$ for $n \ge 1$.
- $[\R^* : \R^+] = 2$, and $[\Z : \{0\}]$ is infinite.
- **Tower law.** For finite $G$ with $H \le K \le G$: $[G : H] = [G : K]\,[K : H]$.

**Left and right cosets can differ.** Compose permutations from right to left. In $S_3$ with $H = \{e, (1\,2)\}$:

| Left cosets | Right cosets |
|:---|:---|
| $H = \{e, (1\,2)\}$ | $H = \{e, (1\,2)\}$ |
| $(1\,3)H = \{(1\,3), (1\,2\,3)\}$ | $H(1\,3) = \{(1\,3), (1\,3\,2)\}$ |
| $(2\,3)H = \{(2\,3), (1\,3\,2)\}$ | $H(2\,3) = \{(2\,3), (1\,2\,3)\}$ |

Only $H$ itself is both a left and a right coset. By contrast, for $A_3 \le S_3$ every left coset is a right coset. This happens whenever the index is 2, which is where normal subgroups begin.

:::caution
$aH = bH$ is tested by $a^{-1}b \in H$, **not** by $ab^{-1} \in H$; the latter is the test for **right** cosets. In an abelian group the two agree, which is why the slip goes unnoticed in $\Z$ and $\Z_n$.
:::

:::exam-tip
A coset $aH$ is a subgroup only when $a \in H$, that is, when $aH = H$: any other coset misses $e$.
:::

## Lagrange's theorem and its corollaries {#lagrange}

:::keyfacts
**Lagrange's theorem.** If $G$ is a finite group and $H \le G$, then $\lvert H\rvert$ divides $\lvert G\rvert$, and
$$[G : H] = \frac{\lvert G\rvert}{\lvert H\rvert}.$$
:::

**Proof.** The left cosets of $H$ partition $G$ into $[G : H]$ blocks, each with $\lvert H\rvert$ elements. So $\lvert G\rvert = [G : H]\,\lvert H\rvert$.

**Corollaries** (with $G$ finite):

1. **The order of an element divides $\lvert G\rvert$:** $o(a) = \lvert\langle a\rangle\rvert$.
2. **$a^{\lvert G\rvert} = e$** for every $a \in G$: write $\lvert G\rvert = o(a)\,m$.
3. **A group of prime order $p$ is cyclic.** Any $a \ne e$ has $o(a) \mid p$ and $o(a) \ne 1$, so $o(a) = p$ and $\langle a\rangle = G$. Its only subgroups are $\{e\}$ and $G$, and it is abelian.
4. **Euler's theorem.** The units $U(n) = \{a \in \Z_n : \gcd(a, n) = 1\}$ form a group under multiplication mod $n$ of order $\varphi(n)$. So if $\gcd(a, n) = 1$, then
   $$a^{\varphi(n)} \equiv 1 \pmod n.$$
5. **Fermat's little theorem.** Take $n = p$ prime, so $\varphi(p) = p - 1$: if $p \nmid a$, then $a^{p-1} \equiv 1 \pmod p$. Hence $a^p \equiv a \pmod p$ for **every** integer $a$.

**Worked examples.**

- $3^{100} \bmod 7$: $3^6 \equiv 1$ and $100 = 6\cdot 16 + 4$, so $3^{100} \equiv 3^4 = 81 \equiv 4$.
- $7^{222} \bmod 10$: $\varphi(10) = 4$ and $222 \equiv 2 \pmod 4$, so $7^{222} \equiv 49 \equiv 9$.
- In a group of order 15, the possible element orders are $1, 3, 5, 15$; an element of order 6 is impossible.

**The converse is false.** If $d \mid \lvert G\rvert$, $G$ need **not** have a subgroup of order $d$. The standard counterexample is $A_4$, of order 12, which has **no subgroup of order 6**.

*Proof sketch.* A subgroup $H$ of index 2 contains the square of every element. If $g \notin H$ and $g^2 \notin H$, then $g^2$ lies in the only other left coset $gH$, so $g^2 = gh$ for some $h \in H$, giving $g = h \in H$: a contradiction. Every 3-cycle $\sigma$ is a square, since $\sigma = \sigma^4 = (\sigma^2)^2$. So $H$ would contain all eight 3-cycles and $e$: at least 9 elements, more than 6.

The subgroups of $A_4$ have orders 1, 2, 3, 4 and 12: ten subgroups in all (one trivial, three of order 2, four of order 3, one Klein group $V_4$, and $A_4$ itself).

:::caution
Lagrange is a **necessary** condition only. It rules out subgroups (no subgroup of order 5 in a group of order 12), but it never proves one exists. The converse does hold for cyclic groups, and Cauchy's theorem gives an element of order $p$ for each **prime** $p \mid \lvert G\rvert$.
:::

## Subgroups of Z and Zn {#subgroups-z-zn}

:::keyfacts
- Every subgroup of $(\Z, +)$ is $n\Z$ for a unique $n \ge 0$.
- $m\Z \subseteq n\Z \iff n \mid m$.
- $\Z_n$ has exactly one subgroup of order $d$ for each divisor $d$ of $n$, namely $\left\langle \frac{n}{d} \right\rangle$, and no others.
:::

**Proof for $\Z$.** Let $H \ne \{0\}$ be a subgroup of $\Z$. It contains a positive integer, since it is closed under negatives. Let $n$ be the least positive element of $H$. Clearly $n\Z \subseteq H$. For $m \in H$, divide: $m = qn + r$ with $0 \le r < n$. Then $r = m - qn \in H$, so $r = 0$ by minimality. Hence $H = n\Z$.

**Consequences in $\Z$.**

- $m\Z \cap n\Z = \operatorname{lcm}(m, n)\Z$ and $m\Z + n\Z = \gcd(m, n)\Z$; the second is Bézout's identity in group form.
- The subgroups containing $6\Z$ are $n\Z$ with $n \mid 6$: $\Z$, $2\Z$, $3\Z$, $6\Z$.
- Every nonzero subgroup $n\Z$ is isomorphic to $\Z$ and has finite index $n$.

**Subgroups of $\Z_n$.** The number of subgroups of $\Z_n$ is $\tau(n)$, the number of positive divisors of $n$. In $\Z_n$, $\langle a\rangle = \langle \gcd(a, n)\rangle$ has order $n / \gcd(a, n)$.

| $n$ | Subgroups of $\Z_n$ (order) | Count $\tau(n)$ |
|:---|:---|:---|
| 12 | $\langle 0\rangle\,(1),\ \langle 6\rangle\,(2),\ \langle 4\rangle\,(3),\ \langle 3\rangle\,(4),\ \langle 2\rangle\,(6),\ \Z_{12}\,(12)$ | 6 |
| 24 | order 6: $\langle 4\rangle = \{0, 4, 8, 12, 16, 20\}$ | 8 |
| $p$ prime | $\{0\}$ and $\Z_p$ | 2 |

For example, $\tau(60) = \tau(2^2\cdot 3\cdot 5) = 3\cdot 2\cdot 2 = 12$, so $\Z_{60}$ has 12 subgroups.

**In $\Z_n$, $H + K$ and $H \cap K$** are the subgroups of orders $\operatorname{lcm}(\lvert H\rvert, \lvert K\rvert)$ and $\gcd(\lvert H\rvert, \lvert K\rvert)$. In $\Z_{36}$, subgroups of orders 12 and 18 meet in the subgroup of order 6, and their sum has order $12\cdot 18/6 = 36$, so it is all of $\Z_{36}$.

:::exam-tip
Order of $\langle a\rangle$ in $\Z_n$ is $n/\gcd(a, n)$. So $\langle 8\rangle$ in $\Z_{12}$ has order $12/4 = 3$ and equals $\langle 4\rangle$. Generators of $\Z_n$ and the general theory of cyclic groups belong to the next topic.
:::

## Quick checks and traps {#exam-tips}

- **Identity first.** A subset without $e$ (or $0$) is never a subgroup.
- **Closure is enough only for finite subsets.** $\N$ in $\Z$ is the standard counterexample.
- **Union** of two subgroups is a subgroup only when one contains the other; a group is never a union of two proper subgroups, but $V_4$ is a union of three.
- **$\lvert HK\rvert = \lvert H\rvert\lvert K\rvert / \lvert H\cap K\rvert$** holds even when $HK$ is not a subgroup. If it does not divide $\lvert G\rvert$, $HK$ is not a subgroup.
- **Coset test:** $aH = bH \iff a^{-1}b \in H$. Left and right cosets of $\{e, (1\,2)\}$ in $S_3$ differ.
- **Lagrange:** subgroup orders and element orders divide $\lvert G\rvert$; $a^{\lvert G\rvert} = e$.
- **Prime order** $\Rightarrow$ cyclic, abelian, exactly two subgroups.
- **Converse fails:** $A_4$ (order 12) has no subgroup of order 6.
- **Counts to memorise:** subgroups of $V_4$: 5; $S_3$: 6; $Q_8$: 6; $A_4$: 10; $\Z_n$: $\tau(n)$.
- **Fermat and Euler:** reduce the exponent mod $p - 1$ or mod $\varphi(n)$ first, but only when $\gcd(a, n) = 1$.
