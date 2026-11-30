# Groups

## Binary operations {#binary-operations}

A **binary operation** on a non-empty set $S$ is a mapping $* : S \times S \to S$, written $(a, b) \mapsto a * b$. Being a mapping *into* $S$ is the **closure** requirement: $a * b$ must be defined for every ordered pair and must lie in $S$.

- Subtraction is a binary operation on $\Z$ but **not** on $\N = \{1, 2, 3, \dots\}$: $2 - 5 \notin \N$.
- Division is not a binary operation on $\Q$ (division by $0$), but it is one on $\Q \setminus \{0\}$.
- Addition is not a binary operation on the odd integers: $1 + 3 = 4$ is even.

A binary operation $*$ on $S$ may be:

| Property | Meaning |
|:---|:---|
| associative | $(a * b) * c = a * (b * c)$ for all $a, b, c$ |
| commutative | $a * b = b * a$ for all $a, b$ |
| has an identity $e$ | $e * a = a * e = a$ for all $a$ (the **same** $e$ for every $a$) |
| has inverses | for each $a$ there is $a'$ with $a * a' = a' * a = e$ |

**Counting binary operations.** On a set with $n$ elements, a binary operation is a filling of the $n \times n$ table with entries from $S$. Each of the $n^2$ cells can be filled in $n$ ways, so

$$\#\{\text{binary operations}\} = n^{n^2}.$$

A **commutative** operation is fixed by the $n$ diagonal cells and the $\binom n2$ cells above the diagonal, that is by $\frac{n(n+1)}{2}$ cells:

$$\#\{\text{commutative binary operations}\} = n^{n(n+1)/2}.$$

For $n = 2$: $16$ operations, $8$ of them commutative. For $n = 3$: $3^9 = 19683$ operations, $3^6 = 729$ commutative.

:::caution
The exponent for commutative operations is $\frac{n(n+1)}{2}$, not $\frac{n(n-1)}{2}$. The diagonal cells $a * a$ are free too.
:::

**Defined operations.** Exam questions define a new operation and ask for the identity or an inverse. On $\Z$ with $a * b = a + b - 3$: from $a * e = a$ we get $e = 3$, and from $a * a' = 3$ we get $a' = 6 - a$. Always check closure and associativity before calling the structure a group.

## Groupoid, semigroup, monoid, group {#structures}

The structures form a ladder, each step adding one axiom.

| Structure $(S, *)$ | Axioms |
|:---|:---|
| **groupoid** (magma) | closure ($*$ is a binary operation on $S$) |
| **semigroup** | groupoid + associativity |
| **monoid** | semigroup + identity element |
| **group** | monoid + every element has an inverse |
| **abelian group** | group + commutativity |

So a **group** is a set $G$ with a binary operation that is associative, has an identity $e$, and in which every $a$ has an inverse $a^{-1}$.

Standard examples at each level ($\N = \{1, 2, 3, \dots\}$):

| Example | Highest level reached | What fails next |
|:---|:---|:---|
| $(\Z, -)$ | groupoid | not associative: $(1 - 2) - 3 \ne 1 - (2 - 3)$ |
| $(\N, +)$ | semigroup | no identity in $\N$ |
| $(2\Z, \times)$, even integers | semigroup | no identity ($1 \notin 2\Z$) |
| $(\N, \times)$, $(\Z, \times)$ | monoid | $2$ has no inverse |
| $(\Z, +)$ | abelian group | — |
| $(\Q\setminus\{0\}, \div)$ | groupoid | not associative |

**One-sided axioms suffice.** If $*$ is associative, there is a **left** identity $e$ ($ea = a$ for all $a$), and every $a$ has a **left** inverse ($a'a = e$), then $(G, *)$ is a group. The same holds with "right" in both places. A mixture (left identity with right inverses) does **not** suffice in general.

**Finite cancellative semigroups.** A **finite** semigroup in which both cancellation laws hold is a group. Finiteness matters: $(\N, +)$ is cancellative but not a group.

:::exam-tip
To classify a structure, climb the ladder: closure, then associativity, then identity, then inverses. Stop at the first failure. The answer is the last level that held.
:::

:::caution
The identity must be **one element that works for all** $a$. On $\Z$ with $a * b = a$, every $b$ is a right identity ($a * b = a$), but no element is a two-sided identity.
:::

## Standard examples of groups {#examples}

**Number systems.**

- $(\Z, +)$, $(\Q, +)$, $(\R, +)$, $(\C, +)$: abelian groups with identity $0$, inverse $-a$.
- $(\Q^*, \times)$, $(\R^*, \times)$, $(\C^*, \times)$, where $^*$ means "remove $0$": abelian groups with identity $1$, inverse $1/a$.
- $(\Q^+, \times)$, $(\R^+, \times)$: abelian groups. But $(\Z^*, \times)$ is **not** a group, since $2$ has no inverse in $\Z$.
- $\{1, -1\}$ and $\{1, -1, i, -i\}$ under multiplication are finite abelian groups.

**Roots of unity.** For $n \ge 1$, $U_n = \{z \in \C : z^n = 1\} = \{1, \omega, \omega^2, \dots, \omega^{n-1}\}$ with $\omega = e^{2\pi i/n}$, is an abelian group of order $n$ under multiplication. If $z^n = w^n = 1$, then $(zw)^n = 1$ and $(z^{-1})^n = 1$. It is **not** a group under addition: $1 + 1 = 2 \notin U_n$.

**Matrices.**

- $M_2(\R)$, all $2 \times 2$ real matrices, is an abelian group under **addition** (identity the zero matrix, inverse $-A$).
- Under **multiplication**, $M_2(\R)$ is only a monoid: singular matrices have no inverse.
- $GL(2, \R) = \{A \in M_2(\R) : \det A \ne 0\}$ is a group under multiplication. It is closed since $\det(AB) = \det A \det B \ne 0$. It is **non-abelian**:
$$\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix} = \begin{pmatrix}2&1\\1&1\end{pmatrix}, \qquad \begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix} = \begin{pmatrix}1&1\\1&2\end{pmatrix}.$$
- $SL(2, \R)$ ($\det = 1$) is also a group. Integer matrices with $\det \ne 0$ are **not** a group: the inverse of $\operatorname{diag}(2, 1)$ is not integral.

**Defined operations on number sets.**

- $\R \setminus \{-1\}$ with $a * b = a + b + ab$: an abelian group. Note $1 + a * b = (1 + a)(1 + b)$, so the identity is $0$ and $a^{-1} = -\frac{a}{1 + a}$.
- $\Q^+$ with $a * b = \frac{ab}{2}$: an abelian group with identity $2$ and $a^{-1} = \frac{4}{a}$.

**Klein's four-group** $V = \{e, a, b, c\}$: every element is its own inverse ($x^2 = e$), and the product of any two distinct non-identity elements is the third. Examples are $\Z_8^* = \{1, 3, 5, 7\}$ under multiplication mod $8$, and $\{I, -I, \operatorname{diag}(1, -1), \operatorname{diag}(-1, 1)\}$ under matrix multiplication. Its structure is studied with cyclic and permutation groups.

**Permutations.** The bijections of a set onto itself form a group under composition (the prerequisite topic on mappings supplies closure, associativity and inverses). For three or more symbols this group is non-abelian. Details come in the topic on permutation groups.

## ℤₙ and its group of units {#zn}

**$\Z_n$ under addition.** $\Z_n = \{0, 1, \dots, n - 1\}$ with $a \oplus b = (a + b) \bmod n$ is an abelian group of order $n$. The identity is $0$, and the inverse of $a \ne 0$ is $n - a$.

**$\Z_n$ under multiplication** is only a monoid: $0$ has no inverse, and more generally $a$ has an inverse mod $n$ $\iff \gcd(a, n) = 1$. (If $ax \equiv 1$, then $\gcd(a, n)$ divides $1$; conversely Bézout gives $ax + ny = 1$.)

**The group of units.**

$$\Z_n^* = \{a \in \Z_n : \gcd(a, n) = 1\}$$

is an abelian group under multiplication mod $n$, with identity $1$. Closure holds because a product of numbers coprime to $n$ is coprime to $n$. Its order is **Euler's function**:

$$|\Z_n^*| = \varphi(n) = n\prod_{p \mid n}\left(1 - \frac1p\right).$$

| $n$ | $\Z_n^*$ | $\varphi(n)$ |
|:---|:---|:---|
| $5$ | $\{1, 2, 3, 4\}$ | $4$ |
| $8$ | $\{1, 3, 5, 7\}$ | $4$ |
| $10$ | $\{1, 3, 7, 9\}$ | $4$ |
| $12$ | $\{1, 5, 7, 11\}$ | $4$ |
| $15$ | $\{1, 2, 4, 7, 8, 11, 13, 14\}$ | $8$ |

**When is $\Z_n \setminus \{0\}$ a group under multiplication?** Exactly when every non-zero class is coprime to $n$, that is when **$n$ is prime**. If $n = rs$ with $1 < r, s < n$, then $r \cdot s = 0$, so the set is not even closed. For $n = p$ prime, $\Z_p^* = \Z_p \setminus \{0\}$ has order $p - 1$.

**Finding an inverse.** Solve $ax \equiv 1 \pmod n$ by trial or by the Euclidean algorithm. For $7$ in $\Z_{15}^*$: $7 \cdot 13 = 91 = 6 \cdot 15 + 1$, so $7^{-1} = 13$.

:::caution
Do not confuse the two inverses in $\Z_n$. The additive inverse of $7$ in $\Z_{15}$ is $8$; the multiplicative inverse of $7$ in $\Z_{15}^*$ is $13$.
:::

:::exam-tip
$\varphi$ is multiplicative on coprime factors: $\varphi(15) = \varphi(3)\varphi(5) = 2 \cdot 4 = 8$, and $\varphi(p^k) = p^k - p^{k-1}$, e.g. $\varphi(8) = 4$.
:::

## Elementary properties {#properties}

Let $G$ be a group with identity $e$. The following hold in **every** group, abelian or not.

:::keyfacts
- **Uniqueness of the identity.** If $e$ and $e'$ are both identities, then $e = ee' = e'$.
- **Uniqueness of inverses.** If $b$ and $c$ are inverses of $a$, then $b = b(ac) = (ba)c = c$.
- $(a^{-1})^{-1} = a$, and $(ab)^{-1} = b^{-1}a^{-1}$ (the order reverses).
- **Cancellation laws.** $ab = ac \Rightarrow b = c$ (left), and $ba = ca \Rightarrow b = c$ (right).
- **Solvability.** For any $a, b$, the equations $ax = b$ and $ya = b$ have **unique** solutions $x = a^{-1}b$ and $y = ba^{-1}$.
:::

**Proof of the reversal law.** $(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = e$, and by uniqueness of inverses $(ab)^{-1} = b^{-1}a^{-1}$. More generally $(a_1a_2\cdots a_k)^{-1} = a_k^{-1}\cdots a_2^{-1}a_1^{-1}$.

**Laws of indices.** Define $a^0 = e$, $a^{n} = a\cdot a^{n-1}$ and $a^{-n} = (a^{-1})^n$. Then $a^ma^n = a^{m+n}$ and $(a^m)^n = a^{mn}$ for all integers $m, n$. But $(ab)^n = a^nb^n$ need **not** hold unless $ab = ba$.

**Criteria for being abelian.** Each of the following forces $G$ to be abelian.

1. **$x^2 = e$ for every $x$.** Then each element is its own inverse, so
$$ab = (ab)^{-1} = b^{-1}a^{-1} = ba.$$
2. **$(ab)^{-1} = a^{-1}b^{-1}$ for all $a, b$.** Since also $(ab)^{-1} = b^{-1}a^{-1}$, every pair of inverses commutes, hence every pair of elements commutes.
3. **$(ab)^2 = a^2b^2$ for all $a, b$.** Expand $abab = aabb$ and cancel $a$ on the left and $b$ on the right: $ba = ab$.

The converse of 1 fails: $\Z_3$ is abelian but $1 + 1 = 2 \ne 0$.

:::caution
$ab = ac \Rightarrow b = c$ is valid in a group, but "$ab = ca \Rightarrow b = c$" is **not**: cancelling $a$ from opposite sides needs commutativity.
:::

**Example.** In $GL(2, \R)$, $(AB)^{-1} = B^{-1}A^{-1}$, while $A^{-1}B^{-1}$ is in general a different matrix: it is $(BA)^{-1}$.

## Cayley tables {#cayley-tables}

For a finite group $G = \{g_1, \dots, g_n\}$, the **Cayley table** (composition table) has the entry $g_ig_j$ in row $g_i$, column $g_j$: row element first.

**Reading a table.**

- The **identity** is the element whose row and column repeat the headers.
- By solvability of $ax = b$ and $ya = b$, **each element appears exactly once in every row and every column** (a Latin square).
- The group is **abelian** $\iff$ the table is **symmetric** about the main diagonal.
- $a^{-1}$ is found where the identity appears in row $a$.
- The diagonal holds the squares: an element with $e$ on the diagonal has order $1$ or $2$.

$\Z_5^*$ under multiplication mod $5$:

| $\times_5$ | $1$ | $2$ | $3$ | $4$ |
|:---:|:---:|:---:|:---:|:---:|
| $1$ | $1$ | $2$ | $3$ | $4$ |
| $2$ | $2$ | $4$ | $1$ | $3$ |
| $3$ | $3$ | $1$ | $4$ | $2$ |
| $4$ | $4$ | $3$ | $2$ | $1$ |

$\Z_8^*$ under multiplication mod $8$ (a Klein four-group):

| $\times_8$ | $1$ | $3$ | $5$ | $7$ |
|:---:|:---:|:---:|:---:|:---:|
| $1$ | $1$ | $3$ | $5$ | $7$ |
| $3$ | $3$ | $1$ | $7$ | $5$ |
| $5$ | $5$ | $7$ | $1$ | $3$ |
| $7$ | $7$ | $5$ | $3$ | $1$ |

Both are abelian of order 4, but they differ: in $\Z_5^*$, $2$ has order $4$ ($2, 4, 3, 1$); in $\Z_8^*$ every diagonal entry is $1$, so every non-identity element has order $2$.

**Filling a partial table.** Use the Latin-square rule and associativity. Example: $G = \{e, a, b, c\}$ is a group with $a^2 = b$. Then $a$ is not of order 2, and order 3 is impossible in a group of order 4 (by Lagrange's theorem, a later topic), so $o(a) = 4$ and $G = \{e, a, a^2, a^3\}$ with $c = a^3$. Hence $c^2 = a^6 = a^2 = b$ and $ac = a^4 = e$.

:::caution
A Latin square is **not** automatically a group table: associativity can still fail. A table passes only when the Latin-square property, an identity and associativity all hold.
:::

:::exam-tip
To test commutativity quickly, compare one off-diagonal pair at a time: entry $(a, b)$ against entry $(b, a)$. One mismatch settles it.
:::

## Order of a group and of an element {#order}

The **order of a group** $|G|$ is the number of its elements (finite or infinite). The **order of an element** $a$, written $o(a)$, is the least positive integer $n$ with $a^n = e$; if no such $n$ exists, $a$ has **infinite order**. Only the identity has order $1$.

:::keyfacts
- If $o(a) = n$, then $a^m = e \iff n \mid m$, and $a^i = a^j \iff i \equiv j \pmod n$. So $a$ has exactly $n$ distinct powers.
- In a **finite** group every element has finite order (the powers cannot all be distinct).
- $o(a^{-1}) = o(a)$, since $(a^{-1})^m = (a^m)^{-1}$.
- $o(ab) = o(ba)$, since $ba = a^{-1}(ab)a$ and $(a^{-1}xa)^m = a^{-1}x^ma$. More generally $o(gxg^{-1}) = o(x)$.
- If $o(a) = n$, then $$o(a^k) = \frac{n}{\gcd(n, k)}.$$
:::

**Proof of the power formula.** Let $d = \gcd(n, k)$. Then $(a^k)^m = e \iff n \mid km \iff \frac nd \mid \frac kd m \iff \frac nd \mid m$, because $\frac nd$ and $\frac kd$ are coprime.

**Orders in $\Z_n$.** In $(\Z_n, +)$ the "power" $a^k$ is $ka$, and $o(1) = n$. So $o(a) = \dfrac{n}{\gcd(n, a)}$. Example: in $\Z_{30}$, $o(12) = \frac{30}{6} = 5$.

**Worked orders.**

| Element | Group | Order |
|:---|:---|:---|
| $i$ | $\C^*$ | $4$ |
| $-1$ | $\R^*$ | $2$ |
| $2$ | $\Q^*$ | infinite |
| $2$ | $\Z_{11}^*$ | $10$ ($2^5 = 32 \equiv -1$) |
| $3$ | $\Z_7^*$ | $6$ ($3, 2, 6, 4, 5, 1$) |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $GL(2, \R)$ | $4$ (rotation by $90^\circ$) |
| $\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$ | $GL(2, \R)$ | $3$ |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $GL(2, \R)$ | infinite ($n$-th power has $n$ in the corner) |

**Products of elements of finite order.** In a non-abelian group, $o(ab)$ is not determined by $o(a)$ and $o(b)$. The two matrices of orders $4$ and $3$ above have product $\begin{pmatrix}1&1\\0&1\end{pmatrix}$, of **infinite** order.

**Elements of order 2.** In a finite group of **even** order, the number of elements of order 2 is **odd** (so at least one exists). Pair each $x$ with $x^{-1}$; the elements left unpaired satisfy $x = x^{-1}$, that is $x^2 = e$. These are $e$ and the elements of order 2. Since $|G|$ is even and the pairs contribute an even number, the unpaired set has even size, and removing $e$ leaves an odd number.

Subgroups, cosets and Lagrange's theorem (which forces $o(a) \mid |G|$) come in the next topic.

## Quick checks and traps {#exam-tips}

- **Counting:** $n^{n^2}$ binary operations on an $n$-set, $n^{n(n+1)/2}$ commutative ones. For $n = 3$: $19683$ and $729$.
- **Classify by climbing:** closure, associativity, identity, inverses, commutativity. $(\Z, -)$ is only a groupoid; $(2\Z, \times)$ only a semigroup; $(\Z, \times)$ only a monoid.
- **Defined operations:** find $e$ from $a * e = a$, then $a^{-1}$ from $a * a^{-1} = e$. For $a * b = a + b + ab$, the identity is $0$ and $-1$ must be removed.
- **$\Z_n \setminus \{0\}$** is a multiplicative group only for $n$ prime; $\Z_n^*$ always is, with $\varphi(n)$ elements.
- **Reversal law:** $(ab)^{-1} = b^{-1}a^{-1}$; $(ab)^n = a^nb^n$ only when $a, b$ commute.
- **Abelian tests:** $x^2 = e$ for all $x$; $(ab)^2 = a^2b^2$ for all $a, b$; a symmetric Cayley table.
- **Order formulas:** $o(a^k) = \frac{n}{\gcd(n, k)}$; in $\Z_n$, $o(a) = \frac{n}{\gcd(n, a)}$; $o(a^{-1}) = o(a)$; $o(ab) = o(ba)$.
- **If $a^m = e$ and $a^k = e$,** then $o(a) \mid \gcd(m, k)$.
- **$GL(2, \R)$** is non-abelian and contains elements of every finite order and of infinite order.
