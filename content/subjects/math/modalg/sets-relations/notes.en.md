# Sets and Relations

## Algebra of sets and De Morgan's laws {#set-algebra}

Work inside a universal set $U$. For $A, B \subseteq U$:

- $A \cup B = \{x : x \in A \text{ or } x \in B\}$, $\;A \cap B = \{x : x \in A \text{ and } x \in B\}$.
- **Difference:** $A \setminus B = \{x \in A : x \notin B\} = A \cap B'$. **Complement:** $A' = U \setminus A$.
- **Equality:** $A = B \iff A \subseteq B$ and $B \subseteq A$. This double inclusion is the standard way to prove any set identity.
- **Power set:** $\mathcal P(A)$ is the set of all subsets of $A$. If $|A| = n$, then $|\mathcal P(A)| = 2^n$, and $A$ has $\binom nk$ subsets of size $k$.

**Laws of the algebra of sets.**

| Law | Union form | Intersection form |
|:---|:---|:---|
| Idempotent | $A \cup A = A$ | $A \cap A = A$ |
| Commutative | $A \cup B = B \cup A$ | $A \cap B = B \cap A$ |
| Associative | $(A \cup B) \cup C = A \cup (B \cup C)$ | $(A \cap B) \cap C = A \cap (B \cap C)$ |
| Distributive | $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ | $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ |
| Absorption | $A \cup (A \cap B) = A$ | $A \cap (A \cup B) = A$ |
| Identity | $A \cup \varnothing = A$ | $A \cap U = A$ |
| Complement | $A \cup A' = U$ | $A \cap A' = \varnothing$ |

:::keyfacts
- **De Morgan's laws:** $(A \cup B)' = A' \cap B'$ and $(A \cap B)' = A' \cup B'$.
- **Relative form:** $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$ and $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$.
- They hold for any family: $\left(\bigcup_i A_i\right)' = \bigcap_i A_i'$ and $\left(\bigcap_i A_i\right)' = \bigcup_i A_i'$.
:::

**Proof idea.** $x \in (A \cup B)' \iff x \notin A \cup B \iff x \notin A$ and $x \notin B \iff x \in A' \cap B'$. Every step is reversible, so both inclusions hold at once.

**Inclusion–exclusion** for finite sets:

$$|A \cup B| = |A| + |B| - |A \cap B|,$$
$$|A \cup B \cup C| = \sum |A| - \sum |A \cap B| + |A \cap B \cap C|.$$

Example: $|A| = 45$, $|B| = 40$, $|C| = 35$, pairwise intersections $15, 12, 10$, triple intersection $5$. Then $|A \cup B \cup C| = 120 - 37 + 5 = 88$.

**Power sets.** $\mathcal P(A \cap B) = \mathcal P(A) \cap \mathcal P(B)$ always. But only $\mathcal P(A) \cup \mathcal P(B) \subseteq \mathcal P(A \cup B)$ holds in general, with equality exactly when $A \subseteq B$ or $B \subseteq A$. For $A = \{1\}$, $B = \{2\}$, the set $\{1, 2\}$ is in $\mathcal P(A \cup B)$ but in neither power set.

:::caution
$\varnothing \subseteq A$ for every $A$, but $\varnothing \in A$ only if $\varnothing$ is listed as an element. Also, $\{\varnothing\} \neq \varnothing$: the first set has one element.
:::

## Symmetric difference {#symmetric-difference}

The **symmetric difference** of $A$ and $B$ is the set of elements in exactly one of them:

$$A \,\Delta\, B = (A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B).$$

Example: $\{1,2,3,4\} \,\Delta\, \{3,4,5,6\} = \{1,2,5,6\}$.

**Properties** (all can be checked with a membership table, or by noting that $x \in A \,\Delta\, B$ exactly when $x$ lies in an odd number of the sets):

- Commutative: $A \,\Delta\, B = B \,\Delta\, A$.
- Associative: $(A \,\Delta\, B) \,\Delta\, C = A \,\Delta\, (B \,\Delta\, C)$. Both sides are the elements lying in an odd number of $A, B, C$.
- $A \,\Delta\, \varnothing = A$, $\;A \,\Delta\, A = \varnothing$, $\;A \,\Delta\, U = A'$, $\;A \,\Delta\, A' = U$.
- **Cancellation:** $A \,\Delta\, B = A \,\Delta\, C \Rightarrow B = C$. Apply $A \,\Delta$ to both sides and use associativity.
- $A \,\Delta\, B = \varnothing \iff A = B$.
- **Intersection distributes over $\Delta$:** $A \cap (B \,\Delta\, C) = (A \cap B) \,\Delta\, (A \cap C)$.
- **Union does not:** $A \cup (B \,\Delta\, C) \neq (A \cup B) \,\Delta\, (A \cup C)$ in general. The right side never contains elements of $A$.

**Counting:**

$$|A \,\Delta\, B| = |A| + |B| - 2|A \cap B|.$$

With $|A| = 10$, $|B| = 15$ and $|A \cap B| = 4$, this gives $|A \,\Delta\, B| = 17$, while $|A \cup B| = 21$.

These facts say that $(\mathcal P(X), \Delta)$ is a group: identity $\varnothing$, and every set is its own inverse. (Groups are the topic after next.)

:::caution
A counterexample kills the union "distributive law" at once: $A = \{1\}$, $B = C = \varnothing$. Then $A \cup (B \,\Delta\, C) = \{1\}$, but $(A \cup B) \,\Delta\, (A \cup C) = \{1\} \,\Delta\, \{1\} = \varnothing$.
:::

:::exam-tip
To test any identity involving $\cup, \cap, \Delta$ and complements, try a membership table with columns for "$x \in A$?", "$x \in B$?", "$x \in C$?". Eight rows settle any three-set identity.
:::

## Cartesian product and relations {#cartesian-product}

The **Cartesian product** is $A \times B = \{(a, b) : a \in A,\ b \in B\}$. Ordered pairs are equal only when $(a, b) = (c, d) \iff a = c,\ b = d$. If $|A| = m$ and $|B| = n$, then $|A \times B| = mn$.

**Identities** (provable by checking each coordinate):

- $A \times (B \cup C) = (A \times B) \cup (A \times C)$.
- $A \times (B \cap C) = (A \times B) \cap (A \times C)$.
- $A \times (B \setminus C) = (A \times B) \setminus (A \times C)$.
- $(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D)$.
- Only an inclusion holds for unions: $(A \times B) \cup (C \times D) \subseteq (A \cup C) \times (B \cup D)$.
- $A \times B = \varnothing \iff A = \varnothing$ or $B = \varnothing$.
- For non-empty $A, B$: $A \times B = B \times A \iff A = B$. So $\times$ is not commutative.

A **relation from $A$ to $B$** is any subset $R \subseteq A \times B$. We write $a \,R\, b$ for $(a, b) \in R$. A relation **on** $A$ is a subset of $A \times A$.

- **Domain:** $\operatorname{dom} R = \{a : (a, b) \in R \text{ for some } b\}$.
- **Range:** $\operatorname{ran} R = \{b : (a, b) \in R \text{ for some } a\}$.
- **Inverse:** $R^{-1} = \{(b, a) : (a, b) \in R\}$. Then $\operatorname{dom} R^{-1} = \operatorname{ran} R$ and $\operatorname{ran} R^{-1} = \operatorname{dom} R$.
- **Composition:** for $R \subseteq A \times B$ and $S \subseteq B \times C$, $\;S \circ R = \{(a, c) : (a, b) \in R \text{ and } (b, c) \in S \text{ for some } b\}$. "First $R$, then $S$", the same order as for maps. It satisfies $(S \circ R)^{-1} = R^{-1} \circ S^{-1}$.

**Counting.** Since a relation is just a subset of $A \times B$, there are $2^{mn}$ relations from $A$ to $B$, and $2^{n^2}$ relations on an $n$-element set.

**Example.** On $\N = \{1, 2, 3, \dots\}$, let $R = \{(x, y) : 2x + y = 10\}$. Then $R = \{(1, 8), (2, 6), (3, 4), (4, 2)\}$, with domain $\{1, 2, 3, 4\}$ and range $\{2, 4, 6, 8\}$.

**Example (composition).** On $\{1, 2, 3\}$, let $R = \{(1,2), (2,3), (3,1), (1,3)\}$. Follow every two-step path $a \to b \to c$:

$$R \circ R = \{(1,3), (1,1), (2,1), (3,2), (3,3)\}.$$

:::caution
Some books write the composition as $R \circ S$ or $RS$ for "first $R$, then $S$". Check the convention in a question before composing. Products of relations with the same set on both sides, such as $R \circ R$, are safe.
:::

## Properties of relations and counting them {#relation-properties}

A relation $R$ on a set $A$ is:

| Property | Condition | In terms of $R$ |
|:---|:---|:---|
| reflexive | $a\,R\,a$ for every $a \in A$ | $\Delta_A \subseteq R$ |
| symmetric | $a\,R\,b \Rightarrow b\,R\,a$ | $R^{-1} = R$ |
| antisymmetric | $a\,R\,b$ and $b\,R\,a \Rightarrow a = b$ | $R \cap R^{-1} \subseteq \Delta_A$ |
| transitive | $a\,R\,b$ and $b\,R\,c \Rightarrow a\,R\,c$ | $R \circ R \subseteq R$ |

Here $\Delta_A = \{(a, a) : a \in A\}$ is the **diagonal** (the identity relation).

**Standard examples** on $\Z$ or $\R$:

- $a \le b$: reflexive, antisymmetric, transitive; not symmetric.
- $a < b$: transitive and antisymmetric (vacuously); not reflexive.
- $\lvert a - b\rvert \le 1$: reflexive and symmetric; **not transitive** ($0 \sim 1$, $1 \sim 2$, but $0 \not\sim 2$).
- $a - b$ odd: symmetric only.
- The empty relation on a non-empty set: symmetric, antisymmetric and transitive, but not reflexive.

**Counting relations on an $n$-element set.** Think of $R$ as an $n \times n$ table of yes/no entries: $n$ diagonal cells and $n(n-1)/2$ off-diagonal pairs $\{(a,b), (b,a)\}$.

| Relations on an $n$-set that are | Number | $n = 3$ | $n = 4$ |
|:---|:---|---:|---:|
| arbitrary | $2^{n^2}$ | $512$ | $65536$ |
| reflexive | $2^{n(n-1)}$ | $64$ | $4096$ |
| symmetric | $2^{n(n+1)/2}$ | $64$ | $1024$ |
| reflexive and symmetric | $2^{n(n-1)/2}$ | $8$ | $64$ |
| antisymmetric | $2^n \cdot 3^{n(n-1)/2}$ | $216$ | $11664$ |
| equivalence relations | Bell number $B_n$ | $5$ | $15$ |
| partial orders | no simple formula | $19$ | $219$ |
| total orders | $n!$ | $6$ | $24$ |

**Why antisymmetric gives $3$:** for each off-diagonal pair you may take neither, $(a, b)$ only, or $(b, a)$ only, but not both. Diagonal cells are free.

:::caution
"Symmetric and transitive $\Rightarrow$ reflexive" is a **false** proof. The argument "$a\,R\,b \Rightarrow b\,R\,a \Rightarrow a\,R\,a$" needs some $b$ with $a\,R\,b$. The empty relation on $\{1\}$ is symmetric and transitive but not reflexive.
:::

:::caution
Antisymmetric is not "not symmetric". The diagonal $\Delta_A$ is both symmetric and antisymmetric; $\{(1,2), (2,1), (1,3)\}$ is neither.
:::

## Equivalence relations and partitions {#equivalence}

An **equivalence relation** is reflexive, symmetric and transitive. The **equivalence class** of $a$ is $[a] = \{x \in A : x \sim a\}$.

A **partition** of $A$ is a family of non-empty, pairwise disjoint subsets (blocks) whose union is $A$.

:::keyfacts
- **Fundamental theorem.** If $\sim$ is an equivalence relation on $A$, then:
  - $a \in [a]$;
  - $[a] = [b] \iff a \sim b$;
  - any two classes are either equal or disjoint.

  So the distinct classes form a partition of $A$. Conversely, every partition defines an equivalence relation: "$a \sim b$ iff $a$ and $b$ lie in the same block".
- These two constructions are inverse to each other. So **equivalence relations on $A$ correspond one-to-one with partitions of $A$.**
:::

**Counting.**

- The number of partitions of an $n$-set into exactly $k$ blocks is the **Stirling number of the second kind** $S(n, k)$. For example, $S(n, 2) = 2^{n-1} - 1$ and $S(n, n-1) = \binom n2$.
- The total is the **Bell number** $B_n = \sum_k S(n, k)$: $B_1, \dots, B_6 = 1, 2, 5, 15, 52, 203$. The recurrence is $B_{n+1} = \sum_{k=0}^{n} \binom nk B_k$.
- An equivalence relation whose classes have sizes $n_1, \dots, n_k$ contains $n_1^2 + \cdots + n_k^2$ ordered pairs. With classes $\{1,2,3\}, \{4,5\}, \{6\}$, it contains $9 + 4 + 1 = 14$ pairs.

**Generated equivalence relation.** To find the smallest equivalence relation containing some given pairs, join the linked elements into blocks; transitivity forces whole blocks. On $\{1, \dots, 5\}$, the pairs $(1,2)$ and $(2,3)$ force the block $\{1,2,3\}$. The blocks are $\{1,2,3\}, \{4\}, \{5\}$, so the relation has $9 + 1 + 1 = 11$ pairs. The reflexive-symmetric closure alone has only $9$: it lacks $(1,3)$ and $(3,1)$.

**Unions and intersections.** The intersection of two equivalence relations is again one. A union need not be: on $\{1,2,3\}$, take the relations with partitions $\{1,2\}\{3\}$ and $\{1\}\{2,3\}$. Their union contains $(1,2)$ and $(2,3)$ but not $(1,3)$.

**Examples of classes.**

- $a \sim b \iff a^2 = b^2$ on $\Z$: the classes are $\{0\}$ and $\{a, -a\}$.
- $(a, b) \sim (c, d) \iff a^2 + b^2 = c^2 + d^2$ on $\R^2$: the classes are the circles centred at the origin, plus the origin itself.

:::exam-tip
$S(n, 2) = 2^{n-1} - 1$: choose the block of a fixed element by deciding, for each of the other $n - 1$ elements, whether it joins. Exclude the case where all of them join. $2^n - 2$ counts **ordered** pairs of blocks, which is double the answer.
:::

## Congruence modulo n {#congruence}

Fix an integer $n \ge 1$. For integers $a, b$:

$$a \equiv b \pmod n \iff n \mid (a - b).$$

Equivalently, $a$ and $b$ leave the same remainder on division by $n$ (remainders as in the division algorithm, $0 \le r < n$).

**It is an equivalence relation.**

- Reflexive: $n \mid 0$.
- Symmetric: $n \mid (a - b) \Rightarrow n \mid (b - a)$.
- Transitive: $a - c = (a - b) + (b - c)$.

**Congruence classes.** The class of $a$ is $[a] = \{a + kn : k \in \Z\}$. By the division algorithm there are exactly $n$ classes, $[0], [1], \dots, [n-1]$, and they partition $\Z$. Their set is $\Z_n = \{[0], [1], \dots, [n-1]\}$.

Example: modulo $7$, $-23 = 7(-4) + 5$, so $-23 \in [5]$, the same class as $5, 12, 47$ and $-2$.

**Compatibility with $+$ and $\times$.** If $a \equiv b$ and $c \equiv d \pmod n$, then

$$a + c \equiv b + d, \qquad ac \equiv bd, \qquad a^k \equiv b^k \pmod n.$$

So the rules $[a] + [b] = [a + b]$ and $[a][b] = [ab]$ do not depend on the representatives chosen. This makes $\Z_n$ an algebraic system (studied with groups and rings).

**Cancellation needs coprimality.** If $ac \equiv bc \pmod n$, then

$$a \equiv b \pmod{\tfrac{n}{\gcd(c, n)}},$$

so $a \equiv b \pmod n$ follows only when $\gcd(c, n) = 1$.

**Counting in a class.** The members of $[r]$ mod $n$ in $\{1, \dots, N\}$ form an arithmetic progression $r, r + n, r + 2n, \dots$ For $[3]$ mod $7$ in $\{1, \dots, 100\}$, the members are $3, 10, \dots, 94$. There are $\frac{94 - 3}{7} + 1 = 14$ of them.

:::caution
$2 \cdot 3 \equiv 2 \cdot 0 \pmod 6$, but $3 \not\equiv 0 \pmod 6$. Dividing a congruence by a factor that shares a divisor with the modulus is the classic wrong step.
:::

:::exam-tip
A relation that looks new is often congruence in disguise. For example, $a \,R\, b \iff 3 \mid (a + 2b)$ on $\Z$. Since $a + 2b = (a - b) + 3b$, we have $3 \mid (a + 2b) \iff 3 \mid (a - b)$. So $R$ is congruence mod $3$, with $3$ classes. By contrast, $3 \mid (a + b)$ fails reflexivity ($1 + 1 = 2$).
:::

## Partial order {#partial-order}

A **partial order** on $A$ is a relation that is **reflexive, antisymmetric and transitive**. The pair $(A, \preceq)$ is a **poset**. Elements $a, b$ are **comparable** if $a \preceq b$ or $b \preceq a$. A **total (linear) order** is a partial order in which every two elements are comparable.

**Standard posets.**

| Poset | Total? | Least | Greatest |
|:---|:---:|:---:|:---:|
| $(\Z, \le)$ | yes | none | none |
| $(\N, \le)$ | yes | $1$ | none |
| $(\N, \mid)$ | no | $1$ | none |
| $(\mathcal P(X), \subseteq)$, $\lvert X\rvert \ge 2$ | no | $\varnothing$ | $X$ |
| divisors of $n$ under $\mid$ | only if $n$ is a prime power | $1$ | $n$ |

:::caution
Divisibility on $\Z$ (or on $\Z \setminus \{0\}$) is **not** a partial order. It is reflexive and transitive, but $2 \mid -2$ and $-2 \mid 2$ with $2 \neq -2$, so antisymmetry fails. On $\N$ it is a partial order.
:::

**Special elements** of a subset $S$ of a poset:

- $m$ is **maximal** if no $x \in S$ has $m \prec x$.
- $g$ is the **greatest** element if $x \preceq g$ for every $x \in S$.
- **Minimal** and **least** elements are defined dually.

The greatest element, if it exists, is unique and is the only maximal element. A poset can have several maximal elements and no greatest one. Every finite non-empty poset has at least one maximal and one minimal element.

**Example.** Take $S = \{2, 3, 4, 6, 8, 12\}$ under divisibility.

- Minimal elements: $2$ and $3$ (nothing else in $S$ divides them).
- Maximal elements: $8$ and $12$ ($8 \nmid 12$ and $12 \nmid 8$).
- There is no least and no greatest element.

**Hasse diagram.** Draw $b$ above $a$ with an edge when $a \prec b$ and nothing lies strictly between them (**$b$ covers $a$**). Loops (reflexivity) and edges implied by transitivity are omitted. For the divisors of $12$, the edges are $1\!-\!2$, $1\!-\!3$, $2\!-\!4$, $2\!-\!6$, $3\!-\!6$, $4\!-\!12$ and $6\!-\!12$.

**Strict orders.** $a \prec b \iff a \preceq b,\ a \neq b$ defines an irreflexive, transitive relation (hence asymmetric). Partial orders and strict orders determine each other.

:::exam-tip
Small counts to remember: on a 3-element set there are $19$ partial orders, of which $3! = 6$ are total orders. On a 2-element set there are $3$: the diagonal and the two total orders.
:::

## Quick checks and traps {#exam-tips}

- **De Morgan:** the complement swaps $\cup$ and $\cap$. $(A \cup B)' = A' \cap B'$, not $A' \cup B'$.
- **Symmetric difference:** $|A \,\Delta\, B| = |A| + |B| - 2|A \cap B|$. $\cap$ distributes over $\Delta$; $\cup$ does not.
- **Products:** $|A \times B| = mn$; relations from $A$ to $B$: $2^{mn}$; on an $n$-set: $2^{n^2}$.
- **Counts on an $n$-set:** reflexive $2^{n(n-1)}$, symmetric $2^{n(n+1)/2}$, both $2^{n(n-1)/2}$, antisymmetric $2^n 3^{n(n-1)/2}$.
- **Equivalence relations = partitions:** Bell numbers $1, 2, 5, 15, 52, 203$. Exactly two classes: $2^{n-1} - 1$.
- **Pairs in an equivalence relation** = sum of the squares of the class sizes.
- **Closure trap:** the smallest equivalence relation containing given pairs must include whole blocks (transitivity), not just the symmetric pairs.
- **Symmetric + transitive does not give reflexive:** think of the empty relation.
- **Congruence:** $\Z_n$ has exactly $n$ classes. You may add and multiply congruences, but cancel only factors coprime to $n$.
- **Partial order:** check antisymmetry. $\mid$ on $\N$ is a partial order; on $\Z$ it is not. Maximal $\neq$ greatest.
- **Union of equivalence relations** can fail transitivity; the intersection is always an equivalence relation.
