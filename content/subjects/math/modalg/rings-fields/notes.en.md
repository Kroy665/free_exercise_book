# Rings, Integral Domains and Fields

## Rings and examples {#rings}

A **ring** $(R, +, \cdot)$ is a non-empty set with two binary operations such that:

1. $(R, +)$ is an **abelian group** (zero $0$, negatives $-a$);
2. multiplication is **associative**: $a(bc) = (ab)c$;
3. both **distributive laws** hold: $a(b + c) = ab + ac$ and $(b + c)a = ba + ca$.

- $R$ is **commutative** if $ab = ba$ for all $a, b$.
- $R$ is a **ring with unity** if there is $1 \in R$ with $1a = a1 = a$ for all $a$.

:::caution
**Convention used here.** Following Mapa and most Indian textbooks, a ring **need not have a unity**; we say "ring with unity" when one is needed. Some books (e.g. M. Artin's *Algebra*) build $1$ into the definition, so that $2\Z$ is not a ring and a subring must contain $1$. Questions in this topic state the convention whenever the answer depends on it.
:::

**Standard examples.**

| Ring | Commutative | Unity | Remark |
|:---|:---:|:---:|:---|
| $\Z, \Q, \R, \C$ | yes | $1$ | $\Q, \R, \C$ are fields |
| $n\Z$ ($n \ge 2$), e.g. $2\Z$ | yes | none | $1 \notin n\Z$ |
| $\Z_n$ (addition and multiplication mod $n$, $n \ge 2$) | yes | $1$ | a field iff $n$ is prime |
| $M_2(\R)$, real $2 \times 2$ matrices | no | $I$ | has zero divisors |
| $M_2(2\Z)$ | no | none | non-commutative, no unity |
| $\Z[i] = \{a + bi : a, b \in \Z\}$ | yes | $1$ | Gaussian integers |
| $C[0,1]$, continuous $f : [0,1] \to \R$, pointwise | yes | constant $1$ | has zero divisors |
| $\Z[x]$, polynomials with integer coefficients | yes | $1$ | not a field |
| $\Z_m \times \Z_n$, componentwise | yes | $(1, 1)$ | never an integral domain |

**Non-examples.** $\N$ and $\{0, 1, 2, \dots\}$ fail: no additive inverses. The odd integers fail: $1 + 1 = 2$ is not odd. $(\Z, +, -)$ fails: subtraction is not associative.

**A ring with unity** $1$ in which $1 = 0$ is the zero ring $\{0\}$, since then $a = a \cdot 1 = a \cdot 0 = 0$. So in every non-zero ring with unity, $1 \ne 0$.

:::exam-tip
To test a ring quickly: check that $(R, +)$ is a group (closure and negatives are where sets usually fail), then closure under multiplication. Associativity and distributivity are inherited when the operations are the usual ones on numbers, matrices or functions.
:::

## Elementary properties {#properties}

For all $a, b, c$ in any ring $R$:

:::keyfacts
- $a \cdot 0 = 0 \cdot a = 0$.
- $a(-b) = (-a)b = -(ab)$ and $(-a)(-b) = ab$.
- $a(b - c) = ab - ac$ and $(b - c)a = ba - ca$.
- The unity, if it exists, is unique; the multiplicative inverse of an element, if it exists, is unique.
:::

**Proof idea for $a0 = 0$** (examined directly): $a0 = a(0 + 0) = a0 + a0$. Add $-(a0)$ to both sides in the group $(R, +)$ to get $a0 = 0$. Then $ab + a(-b) = a(b + (-b)) = a0 = 0$, so $a(-b) = -(ab)$. Hence $(-1)(-1) = 1$ is forced by the distributive laws; it is not a convention.

**Squares and the binomial theorem.** In any ring,

$$(a + b)^2 = a^2 + ab + ba + b^2.$$

So $(a + b)^2 = a^2 + 2ab + b^2$ for all $a, b$ **if and only if** $R$ is commutative. Likewise $(ab)^2 = a^2b^2$ and the binomial theorem need commutativity. In $M_2(\R)$, with $A = \begin{pmatrix}1&1\\0&0\end{pmatrix}$ and $B = \begin{pmatrix}0&0\\1&0\end{pmatrix}$, $AB \ne BA$, and the identity fails.

**Boolean rings.** If $a^2 = a$ for **every** $a \in R$, then:

- $2a = 0$ for all $a$: expand $(a + a)^2 = a + a$ to get $4a = 2a$, so $2a = 0$, i.e. $-a = a$;
- $R$ is commutative: expand $(a + b)^2 = a + b$ to get $ab + ba = 0$, so $ab = -ba = ba$.

Example: $\Z_2 \times \Z_2$ is a Boolean ring with four elements, and $(1,0)(0,1) = (0,0)$ shows it has zero divisors.

:::caution
**No cancellation in a general ring.** In $\Z_6$: $2 \cdot 1 = 2 \cdot 4 = 2$, yet $1 \ne 4$. From $ab = ac$ with $a \ne 0$ you may conclude $b = c$ only in an integral domain (or when $a$ is a unit).
:::

## Zero divisors, units, nilpotents, idempotents {#special-elements}

Let $R$ be a ring and $a \in R$.

- **Zero divisor:** $a \ne 0$ and $ab = 0$ or $ba = 0$ for some $b \ne 0$.
- **Unit** (in a ring with unity): $ab = ba = 1$ for some $b$. The units form a group $U(R)$ under multiplication.
- **Nilpotent:** $a^k = 0$ for some $k \ge 1$.
- **Idempotent:** $a^2 = a$. ($0$ and $1$ always are; the others are called non-trivial.)

**Links between them.**

- A unit is never a zero divisor: $ab = 0 \Rightarrow b = a^{-1}ab = 0$.
- A non-zero nilpotent is a zero divisor: if $k$ is least with $a^k = 0$, then $a \cdot a^{k-1} = 0$ with $a^{k-1} \ne 0$.
- An idempotent $e \ne 0, 1$ is a zero divisor: $e(1 - e) = e - e^2 = 0$.
- In a **finite** commutative ring with unity, every non-zero element is either a unit or a zero divisor.

**In $\Z_n$**, write $n = p_1^{e_1} \cdots p_k^{e_k}$:

| Elements of $\Z_n$ | Condition on $a$ | Number |
|:---|:---|:---|
| units | $\gcd(a, n) = 1$ | $\varphi(n)$ |
| non-zero zero divisors | $a \ne 0$, $\gcd(a, n) > 1$ | $n - 1 - \varphi(n)$ |
| nilpotents (with $0$) | $p_1 p_2 \cdots p_k \mid a$ | $n / (p_1 \cdots p_k)$ |
| idempotents (with $0, 1$) | $a \equiv 0$ or $1 \pmod{p_i^{e_i}}$ for each $i$ | $2^k$ |

**Worked example, $\Z_{12}$** ($12 = 2^2 \cdot 3$): units $\{1, 5, 7, 11\}$; zero divisors $\{2, 3, 4, 6, 8, 9, 10\}$ ($12 - 1 - 4 = 7$); nilpotents $\{0, 6\}$ ($12/6 = 2$); idempotents $\{0, 1, 4, 9\}$ ($2^2 = 4$; check $4^2 = 16 = 4$, $9^2 = 81 = 9$).

**Inverse of a unit** by the extended Euclidean algorithm: in $\Z_{16}$, $5 \cdot 13 = 65 = 4 \cdot 16 + 1$, so $5^{-1} = 13$.

**Other rings.**

- $M_2(\R)$: units are the matrices with $\det \ne 0$; every non-zero singular matrix is a zero divisor; $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ is nilpotent and $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ is idempotent. A $2 \times 2$ matrix $A$ is nilpotent iff $\operatorname{tr}A = \det A = 0$ (then $A^2 = 0$ by Cayley–Hamilton).
- $\Z[i]$: $a + bi$ is a unit iff $a^2 + b^2 = 1$, so $U(\Z[i]) = \{\pm 1, \pm i\}$.
- $\Z$: units $\pm 1$ only.

:::caution
A polynomial of degree $d$ can have **more than $d$ roots** in a ring with zero divisors. In $\Z_8$, $x^2 = 1$ has the four roots $1, 3, 5, 7$. The bound "at most $d$ roots" needs an integral domain.
:::

## Integral domains {#integral-domains}

An **integral domain** is a commutative ring with unity $1 \ne 0$ that has **no zero divisors**:

$$ab = 0 \implies a = 0 \text{ or } b = 0.$$

(Some books omit the unity from the definition. Every question here uses rings with unity, so the answer does not depend on this.)

**Cancellation.** In a commutative ring, "no zero divisors" is equivalent to the cancellation law

$$ab = ac,\ a \ne 0 \implies b = c,$$

because $ab = ac \iff a(b - c) = 0$.

**Examples.** $\Z$, $\Z[i]$, $\Z[\sqrt2] = \{a + b\sqrt2 : a, b \in \Z\}$, $\Z[x]$, and every field.

**Non-examples.**

- $\Z_n$ for composite $n = rs$ ($1 < r, s < n$): $r \cdot s = 0$ in $\Z_n$.
- $\Z \times \Z$: $(1, 0)(0, 1) = (0, 0)$. A product of two non-zero rings is never an integral domain.
- $C[0,1]$: $f$ zero on $[0, \tfrac12]$ and $g$ zero on $[\tfrac12, 1]$, both non-zero, give $fg = 0$.
- $M_2(\R)$: not commutative, and $\begin{pmatrix}0&1\\0&0\end{pmatrix}^2 = 0$.
- $2\Z$: no zero divisors, but no unity.

:::keyfacts
- **Theorem.** For $n \ge 2$, $\Z_n$ is an integral domain $\iff n$ is prime.
- *Proof.* Composite $n$ gives zero divisors as above. If $n = p$ is prime and $ab \equiv 0 \pmod p$, then $p \mid ab$, so $p \mid a$ or $p \mid b$ by Euclid's lemma.
:::

**Polynomials over an integral domain.** If $D$ is an integral domain, so is $D[x]$, and $\deg(fg) = \deg f + \deg g$. A non-zero polynomial of degree $d$ over $D$ has at most $d$ roots in $D$.

:::exam-tip
To show a ring is **not** an integral domain, produce two non-zero elements with product $0$. In $\Z_n$ take any factorisation of $n$; in a product ring take $(1, 0)$ and $(0, 1)$; for functions use disjoint "supports".
:::

## Fields and division rings {#fields}

A **field** is a commutative ring with unity $1 \ne 0$ in which **every non-zero element is a unit**. Examples: $\Q$, $\R$, $\C$, $\Z_p$ ($p$ prime), and $\Q(\sqrt2)$ (see the next section).

:::keyfacts
- **A field has no zero divisors**, so every field is an integral domain. If $ab = 0$ and $a \ne 0$, then $b = a^{-1}(ab) = a^{-1}0 = 0$.
- **Every finite integral domain is a field.** For $a \ne 0$ the map $x \mapsto ax$ is one-one by cancellation, hence onto because $D$ is finite. So $ax = 1$ for some $x$.
- **Hence, for $n \ge 2$:** $\Z_n$ is a field $\iff \Z_n$ is an integral domain $\iff n$ is prime.
:::

The converse of the first fact fails for infinite rings: $\Z$ is an integral domain, but $2$ has no inverse in $\Z$. Likewise $\Z[i]$ and $\Z[x]$ are integral domains that are not fields.

**The hierarchy:**

$$\text{fields} \subsetneq \text{integral domains} \subsetneq \text{commutative rings with unity} \subsetneq \text{rings}.$$

| Ring | Integral domain | Field | Reason |
|:---|:---:|:---:|:---|
| $\Z_7$ | yes | yes | $7$ prime |
| $\Z_9$ | no | no | $3 \cdot 3 = 0$ |
| $\Z$, $\Z[i]$ | yes | no | $2$ is not a unit |
| $\Q(\sqrt2)$ | yes | yes | $(a + b\sqrt2)^{-1}$ exists |
| $\Z_3 \times \Z_3$ | no | no | $(1,0)(0,1) = 0$ |

**Solving equations in $\Z_p$.** Since $\Z_p$ is a field, $ax + b = c$ has the unique solution $x = a^{-1}(c - b)$. In $\Z_5$: $4x + 3 = 1 \Rightarrow 4x = -2 = 3$; $4^{-1} = 4$ (as $16 = 1$), so $x = 12 = 2$. Check: $8 + 3 = 11 = 1$.

**Division rings.** A **division ring** (skew field) is a ring with unity $1 \ne 0$ in which every non-zero element is a unit, without requiring commutativity. A commutative division ring is a field. The real quaternions $\mathbb{H}$, with $i^2 = j^2 = k^2 = ijk = -1$, form a division ring that is not a field ($ij = k = -ji$). By Wedderburn's theorem, every **finite** division ring is commutative, hence a field.

:::caution
"No zero divisors" alone does not make a field: you need inverses. The finiteness in "finite integral domain $\Rightarrow$ field" is essential, as $\Z$ shows.
:::

## Sub-rings and sub-fields {#subrings}

A **sub-ring** of $R$ is a non-empty subset $S$ that is itself a ring under the same operations.

:::keyfacts
- **Sub-ring test.** A non-empty $S \subseteq R$ is a sub-ring $\iff$ $a - b \in S$ and $ab \in S$ for all $a, b \in S$.
- **Sub-field test.** A subset $K$ of a field $F$ containing a non-zero element is a sub-field $\iff$ $a - b \in K$ for all $a, b \in K$, and $ab^{-1} \in K$ for all $a, b \in K$ with $b \ne 0$.
:::

The first condition makes $(S, +)$ a subgroup; associativity and distributivity are inherited. Under our convention a sub-ring need not contain the unity of $R$. (Books that require a unity also require $1_R \in S$.)

**Sub-rings of $\Z$** are exactly $n\Z$, $n = 0, 1, 2, \dots$: every additive subgroup of $\Z$ is $n\Z$, and $n\Z$ is closed under multiplication. The non-negative integers are **not** a sub-ring (no $-1$).

**Sub-rings of $\Z_n$**: the additive subgroups $\langle d \rangle$ for $d \mid n$, one for each positive divisor $d$ of $n$. For example, $\{0, 3\}$ and $\{0, 2, 4\}$ are sub-rings of $\Z_6$. Curiously, $\{0, 2, 4\}$ has its own unity $4$ (since $4 \cdot 2 = 2$, $4 \cdot 4 = 4$), different from $1$.

**Other examples.** $\Z \subset \Z[i] \subset \C$; the diagonal and the upper-triangular matrices are sub-rings of $M_2(\R)$; $\Z$ is a sub-ring but not a sub-field of $\Q$.

**Intersection and union.** The intersection of sub-rings is a sub-ring. A union usually is not: $2 \in 2\Z \cup 3\Z$ and $3 \in 2\Z \cup 3\Z$, but $2 + 3 = 5 \notin 2\Z \cup 3\Z$.

**$\Q(\sqrt2) = \{a + b\sqrt2 : a, b \in \Q\}$ is a sub-field of $\R$.** Differences and products stay in the set:
$$(a + b\sqrt2)(c + d\sqrt2) = (ac + 2bd) + (ad + bc)\sqrt2.$$
For $a + b\sqrt2 \ne 0$, $a^2 - 2b^2 \ne 0$ (as $\sqrt2$ is irrational), and
$$\frac{1}{a + b\sqrt2} = \frac{a}{a^2 - 2b^2} - \frac{b}{a^2 - 2b^2}\sqrt2 \in \Q(\sqrt2).$$
Example: $(1 + \sqrt2)^{-1} = -1 + \sqrt2$.

:::caution
$\{a + b\sqrt[3]{2} : a, b \in \Q\}$ is **not** a sub-ring of $\R$: $\sqrt[3]2 \cdot \sqrt[3]2 = \sqrt[3]4$ is not of that form. The correct field is $\{a + b\sqrt[3]2 + c\sqrt[3]4 : a, b, c \in \Q\}$. Also $\Z[\sqrt2]$ is a sub-ring of $\R$ but not a sub-field: $2$ has no inverse in it.
:::

**Every sub-field of $\R$ contains $\Q$**: it contains $1$, hence all integers, hence all quotients. So $\Q$ is the smallest sub-field of $\R$ (and of $\C$). Ideals and ring homomorphisms are beyond this syllabus: an ideal is a sub-ring that also absorbs multiplication by all of $R$.

## Characteristic {#characteristic}

The **characteristic** of a ring $R$ is the least positive integer $n$ with $na = \underbrace{a + \cdots + a}_{n} = 0$ for **all** $a \in R$. If no such $n$ exists, $\operatorname{char} R = 0$.

In a ring with unity, $na = (n1)a$, so **$\operatorname{char} R$ is the additive order of $1$** (or $0$ if that order is infinite).

| Ring | Characteristic |
|:---|:---|
| $\Z$, $\Q$, $\R$, $\C$, $\Z[i]$ | $0$ |
| $\Z_n$ | $n$ |
| $\Z_m \times \Z_n$ | $\operatorname{lcm}(m, n)$ |
| $\Z \times \Z_n$ | $0$ |
| $M_2(\Z_p)$, $\Z_p[x]$ | $p$ |

**Product rings.** $k(1, 1) = (0, 0)$ in $\Z_m \times \Z_n$ iff $m \mid k$ and $n \mid k$, so the characteristic is $\operatorname{lcm}(m, n)$, not $mn$. Example: $\operatorname{char}(\Z_6 \times \Z_{10}) = 30$.

:::keyfacts
- **The characteristic of an integral domain is $0$ or a prime.** If $\operatorname{char} D = n = rs$ with $1 < r, s < n$, then $(r1)(s1) = n1 = 0$, so $r1 = 0$ or $s1 = 0$, contradicting the minimality of $n$.
- Hence a field has characteristic $0$ or a prime $p$. A field of characteristic $0$ contains a copy of $\Q$; one of characteristic $p$ contains a copy of $\Z_p$.
- A finite integral domain has prime characteristic $p$, and $p$ divides its order (the additive order of $1$ divides $\lvert D\rvert$ by Lagrange). In fact a finite field has $p^m$ elements.
- **"Freshman's dream".** In a commutative ring of prime characteristic $p$, $(a + b)^p = a^p + b^p$, because $p \mid \binom{p}{k}$ for $0 < k < p$.
:::

:::caution
The converse fails: a **prime characteristic does not make a ring an integral domain**. $\Z_2 \times \Z_2$ and $\Z_3 \times \Z_3$ have prime characteristics $2$ and $3$ but have zero divisors. Also, characteristic $p$ does not force finiteness: $\Z_p[x]$ is infinite with characteristic $p$. But characteristic $0$ does force a ring to be infinite.
:::

## Quick checks and traps {#exam-tips}

- **Convention first.** Here a ring need not have a unity; then $2\Z$ is a ring and $n\Z$ ($n \ge 0$) are all the sub-rings of $\Z$.
- **Counts in $\Z_n$**, with $n = p_1^{e_1}\cdots p_k^{e_k}$: units $\varphi(n)$; non-zero zero divisors $n - 1 - \varphi(n)$; nilpotents $n/(p_1\cdots p_k)$; idempotents $2^k$. For $\Z_{20}$: $8$, $11$, $2$, $4$.
- **Product rings:** $U(\Z_m \times \Z_n) = U(\Z_m) \times U(\Z_n)$ has $\varphi(m)\varphi(n)$ elements; in a finite commutative ring with unity, zero divisors number $\lvert R\rvert - 1 - \lvert U(R)\rvert$.
- **$\Z_n$:** field $\iff$ integral domain $\iff$ $n$ prime. $\Z_9$ is not a field even though $9 = 3^2$ is a prime power.
- **Finite integral domain $\Rightarrow$ field;** field $\Rightarrow$ integral domain; integral domain $\not\Rightarrow$ field ($\Z$).
- **Characteristic:** $0$ or prime for an integral domain; $\operatorname{char}(\Z_m \times \Z_n) = \operatorname{lcm}(m, n)$; prime characteristic does not imply no zero divisors.
- **More roots than the degree** signals zero divisors: $x^2 = 1$ in $\Z_8$ has 4 roots.
- **Inverse in $\Q(\sqrt2)$:** multiply by the conjugate; the denominator is $a^2 - 2b^2$, not $a^2 + 2b^2$.
- **Units of $\Z[i]$:** only $\pm 1, \pm i$ (norm $1$).
