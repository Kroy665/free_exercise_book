import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qlib import Topic, eq

T = Topic("math.modalg.sets-relations")

# 1
T.single(1, ["set-algebra"],
    r"Let $U = \{1, 2, 3, 4, 5, 6\}$, $A = \{1, 2, 3, 4\}$ and $B = \{3, 4, 5\}$. Then $(A \cup B)'$ equals",
    [r"$\{6\}$", r"$\{1, 2, 5, 6\}$", r"$\{5, 6\}$", r"$\{1, 2, 6\}$"],
    r"""$A \cup B = \{1, 2, 3, 4, 5\}$, so $(A \cup B)' = \{6\}$.

Check with De Morgan: $A' = \{5, 6\}$, $B' = \{1, 2, 6\}$, and
$$A' \cap B' = \{6\}.$$
$\{1, 2, 5, 6\} = A' \cup B' = (A \cap B)'$ is the other De Morgan law: it uses the wrong operation. $\{5, 6\}$ and $\{1, 2, 6\}$ are just $A'$ and $B'$.""")

# 2
T.single(2, ["set-algebra"],
    r"Of $100$ students, $45$ study Algebra, $40$ Analysis and $35$ Geometry; $15$ study Algebra and Analysis, $12$ Analysis and Geometry, $10$ Algebra and Geometry, and $5$ study all three. How many study none of the three?",
    [r"$12$", r"$17$", r"$7$", r"$22$"],
    r"""Inclusion–exclusion:
$$|A \cup B \cup C| = (45 + 40 + 35) - (15 + 12 + 10) + 5 = 120 - 37 + 5 = 88.$$
So $100 - 88 = 12$ study none.

$17$ forgets to add back the triple intersection ($120 - 37 = 83$). $7$ adds it twice.""")

# 3
T.single(2, ["set-algebra"],
    r"For sets $A$ and $B$, $\mathcal P(A) \cup \mathcal P(B) = \mathcal P(A \cup B)$ holds if and only if",
    [r"$A \subseteq B$ or $B \subseteq A$", r"$A \cap B = \varnothing$", r"$A = B$", r"always (for all $A, B$)"],
    r"""Always $\mathcal P(A) \cup \mathcal P(B) \subseteq \mathcal P(A \cup B)$. The question is whether $A \cup B$ itself is a subset of $A$ or of $B$:

- If $A \subseteq B$, then $A \cup B = B$ and both sides equal $\mathcal P(B)$.
- If neither contains the other, pick $a \in A \setminus B$ and $b \in B \setminus A$. Then $\{a, b\} \in \mathcal P(A \cup B)$, but it is in neither $\mathcal P(A)$ nor $\mathcal P(B)$.

"$A = B$" is sufficient but not necessary. "Always" fails for $A = \{1\}$, $B = \{2\}$. Disjointness is the worst case, not the condition. (Contrast: $\mathcal P(A \cap B) = \mathcal P(A) \cap \mathcal P(B)$ always.)""")

# 4
T.single(1, ["symmetric-difference"],
    r"If $A = \{1, 2, 3, 4\}$ and $B = \{3, 4, 5, 6\}$, then $A \,\Delta\, B$ is",
    [r"$\{1, 2, 5, 6\}$", r"$\{3, 4\}$", r"$\{1, 2\}$", r"$\{1, 2, 3, 4, 5, 6\}$"],
    r"""$A \,\Delta\, B$ is the set of elements in exactly one of the sets:
$$A \,\Delta\, B = (A \cup B) \setminus (A \cap B) = \{1, \ldots, 6\} \setminus \{3, 4\} = \{1, 2, 5, 6\}.$$
$\{3, 4\}$ is $A \cap B$, $\{1, 2\}$ is only $A \setminus B$, and $\{1, \ldots, 6\}$ is $A \cup B$.""")

# 5
T.single(2, ["symmetric-difference"],
    r"If $|A| = 10$, $|B| = 15$ and $|A \cap B| = 4$, then $|A \,\Delta\, B|$ equals",
    [r"$17$", r"$21$", r"$25$", r"$13$"],
    r"""Elements of $A \cap B$ are counted in both $|A|$ and $|B|$, and must be removed from both:
$$|A \,\Delta\, B| = |A| + |B| - 2|A \cap B| = 25 - 8 = 17.$$
$21 = |A \cup B|$ removes the common part only once. Check: $|A \setminus B| = 6$ and $|B \setminus A| = 11$, so the total is $17$.""")

# 6
T.single(2, ["symmetric-difference"],
    r"Which of the following is **not** an identity for all sets $A, B, C$ in a universal set $U$?",
    [r"$A \cup (B \,\Delta\, C) = (A \cup B) \,\Delta\, (A \cup C)$",
     r"$A \cap (B \,\Delta\, C) = (A \cap B) \,\Delta\, (A \cap C)$",
     r"$A \,\Delta\, (B \,\Delta\, C) = (A \,\Delta\, B) \,\Delta\, C$",
     r"$A \,\Delta\, A' = U$"],
    r"""Union does **not** distribute over $\Delta$. Take $A = \{1\}$, $B = C = \varnothing$:
$$A \cup (B \,\Delta\, C) = \{1\}, \qquad (A \cup B) \,\Delta\, (A \cup C) = \{1\} \,\Delta\, \{1\} = \varnothing.$$
The right side never contains an element of $A$.

The others hold. Intersection distributes over $\Delta$. $\Delta$ is associative (both sides are the elements in an odd number of the sets). $A$ and $A'$ are disjoint with union $U$, so $A \,\Delta\, A' = U$.""")

# 7
T.assertion_reason(3, ["symmetric-difference"],
    r"For subsets $A, B, C$ of a set $X$, if $A \,\Delta\, B = A \,\Delta\, C$, then $B = C$.",
    r"$\Delta$ is associative on $\mathcal P(X)$, $A \,\Delta\, \varnothing = A$, and $A \,\Delta\, A = \varnothing$ for every $A \subseteq X$.",
    0,
    r"""Both are true. The reason gives exactly the cancellation argument: apply $A \,\Delta$ to both sides and use associativity:
$$B = \varnothing \,\Delta\, B = (A \,\Delta\, A) \,\Delta\, B = A \,\Delta\, (A \,\Delta\, B) = A \,\Delta\, (A \,\Delta\, C) = C.$$
So R explains A. (In group language, $(\mathcal P(X), \Delta)$ is a group in which every element is its own inverse, and groups have cancellation.) Contrast: $A \cup B = A \cup C$ does **not** imply $B = C$.""")

# 8
T.single(1, ["cartesian-product"],
    r"If $|A| = 3$ and $|B| = 4$, the number of relations from $A$ to $B$ is",
    [r"$4096$", r"$64$", r"$128$", r"$12$"],
    r"""A relation from $A$ to $B$ is any subset of $A \times B$, and $|A \times B| = 12$. So there are
$$2^{12} = 4096$$
relations.

$12$ counts the ordered pairs, not the subsets. $64 = 4^3$ counts the **maps** $A \to B$, which are special relations.""")

# 9
T.statements(2, ["cartesian-product"],
    r"Consider the following statements about arbitrary sets $A, B, C, D$:",
    [r"$A \times (B \cup C) = (A \times B) \cup (A \times C)$.",
     r"$(A \times B) \cup (C \times D) = (A \cup C) \times (B \cup D)$.",
     r"If $A$ and $B$ are non-empty and $A \times B = B \times A$, then $A = B$."],
    [r"1 and 3 only", r"1 and 2 only", r"2 and 3 only", r"1, 2 and 3"],
    r"""1. **True:** $(a, x)$ with $x \in B \cup C$ lies in $A \times B$ or in $A \times C$.

2. **False:** only $\subseteq$ holds. With $A = B = \{1\}$ and $C = D = \{2\}$, the left side is $\{(1,1), (2,2)\}$, but the right side also contains $(1, 2)$ and $(2, 1)$.

3. **True:** take $a \in A$ and $b \in B$. Then $(a, b) \in B \times A$, so $a \in B$; hence $A \subseteq B$, and similarly $B \subseteq A$. Non-emptiness matters: $\varnothing \times \{1\} = \{1\} \times \varnothing$.""")

# 10
T.single(1, ["cartesian-product"],
    r"On $\N = \{1, 2, 3, \ldots\}$, let $R = \{(x, y) : 2x + y = 10\}$. The domain of $R$ is",
    [r"$\{1, 2, 3, 4\}$", r"$\{2, 4, 6, 8\}$", r"$\{1, 2, 3, 4, 5\}$", r"$\{0, 1, 2, 3, 4, 5\}$"],
    r"""We need $y = 10 - 2x \ge 1$, so $x \le 4$:
$$R = \{(1, 8), (2, 6), (3, 4), (4, 2)\}.$$
The domain (the first coordinates) is $\{1, 2, 3, 4\}$.

$\{2, 4, 6, 8\}$ is the range. Including $x = 5$ gives $y = 0 \notin \N$, and $0$ itself is not in $\N$ here.""")

# 11
T.single(2, ["cartesian-product"],
    r"On $\{1, 2, 3\}$, let $R = \{(1,2), (2,3), (3,1), (1,3)\}$. Then $R \circ R = \{(a, c) : (a, b), (b, c) \in R \text{ for some } b\}$ is",
    [r"$\{(1,1), (1,3), (2,1), (3,2), (3,3)\}$",
     r"$\{(1,3), (2,1), (3,2)\}$",
     r"$\{(1,1), (1,3), (2,1), (3,2)\}$",
     r"$\{(1,1), (2,2), (3,3)\}$"],
    r"""List every two-step path $a \to b \to c$:
$$1 \to 2 \to 3,\quad 1 \to 3 \to 1,\quad 2 \to 3 \to 1,\quad 3 \to 1 \to 2,\quad 3 \to 1 \to 3.$$
So $R \circ R = \{(1,3), (1,1), (2,1), (3,2), (3,3)\}$.

$\{(1,3), (2,1), (3,2)\}$ forgets the paths through the extra pair $(1, 3)$. Note that $(2, 1) \in R \circ R$ but $(2,1) \notin R$, so $R \circ R \not\subseteq R$ and $R$ is not transitive.""")

# 12
T.single(1, ["relation-properties"],
    r"The number of reflexive relations on a set with $4$ elements is",
    [r"$4096$", r"$65536$", r"$1024$", r"$16$"],
    r"""A reflexive relation must contain all $4$ diagonal pairs. Each of the other $16 - 4 = 12$ ordered pairs is free, so there are
$$2^{n(n-1)} = 2^{12} = 4096$$
reflexive relations.

$65536 = 2^{16}$ counts all relations. $1024 = 2^{10}$ counts the symmetric ones.""")

# 13
T.single(2, ["relation-properties"],
    r"On $\Z$, define $a \,R\, b \iff \lvert a - b\rvert \le 1$. Then $R$ is",
    [r"reflexive and symmetric but not transitive",
     r"an equivalence relation",
     r"reflexive and transitive but not symmetric",
     r"symmetric and transitive but not reflexive"],
    r"""- Reflexive: $|a - a| = 0 \le 1$.
- Symmetric: $|a - b| = |b - a|$.
- **Not transitive:** $0 \,R\, 1$ and $1 \,R\, 2$, but $|0 - 2| = 2 > 1$.

So it is not an equivalence relation: "closeness" relations are the standard non-transitive example.""")

# 14
T.assertion_reason(2, ["relation-properties"],
    r"Every symmetric and transitive relation on a non-empty set is reflexive.",
    r"If $R$ is symmetric and transitive and $a \,R\, b$, then $b \,R\, a$, and hence $a \,R\, a$.",
    3,
    r"""**R is true:** from $a \,R\, b$ and $b \,R\, a$, transitivity gives $a \,R\, a$.

**A is false:** the argument needs, for each $a$, some $b$ with $a \,R\, b$. The empty relation on $\{1\}$ is symmetric and transitive (vacuously), but $(1, 1) \notin R$. Likewise, $\{(1,1)\}$ on $\{1, 2\}$ is not reflexive.

So A is false and R is true.""")

# 15
T.single(3, ["relation-properties"],
    r"The number of antisymmetric relations on a set with $3$ elements is",
    [r"$216$", r"$64$", r"$27$", r"$512$"],
    r"""The $3$ diagonal pairs are free: $2^3$ ways. For each of the $3$ unordered pairs $\{a, b\}$ with $a \ne b$ there are $3$ allowed choices: neither, $(a, b)$ only, or $(b, a)$ only. So
$$2^3 \cdot 3^3 = 216.$$
$27 = 3^3$ forbids the diagonal, which counts the asymmetric relations. $64 = 2^3 \cdot 2^3$ wrongly allows only two choices per pair.""")

# 16
T.match(3, ["relation-properties", "equivalence", "partial-order"],
    r"Let $A = \{1, 2, 3\}$. Match each kind of relation on $A$ with the number of such relations.",
    [r"A. all relations on $A$", r"B. relations that are reflexive and symmetric",
     r"C. equivalence relations", r"D. partial orders"],
    [r"1. $19$", r"2. $512$", r"3. $5$", r"4. $8$"],
    [r"A-2, B-4, C-3, D-1", r"A-2, B-3, C-4, D-1", r"A-1, B-4, C-3, D-2", r"A-2, B-4, C-1, D-3"],
    r"""- **A:** $2^{9} = 512$.
- **B:** the diagonal is forced, and each of the $3$ off-diagonal pairs $\{(a,b), (b,a)\}$ is in or out together: $2^3 = 8$.
- **C:** equivalence relations correspond to partitions of $A$: $\{123\}$, $\{1\}\{23\}$, $\{2\}\{13\}$, $\{3\}\{12\}$, $\{1\}\{2\}\{3\}$. That is $B_3 = 5$.
- **D:** $1$ (the diagonal) $+\ 6$ (one comparable pair) $+\ 6$ (total orders) $+\ 3$ (one element below both others) $+\ 3$ (one element above both others) $= 19$.

Key: A-2, B-4, C-3, D-1.""")

# 17
T.single(2, ["equivalence"],
    r"The number of equivalence relations on the set $\{1, 2, 3, 4\}$ is",
    [r"$15$", r"$16$", r"$14$", r"$52$"],
    r"""Equivalence relations correspond to partitions, so we count partitions of a 4-set by block sizes:
$$\underbrace{1}_{4} + \underbrace{4}_{3+1} + \underbrace{3}_{2+2} + \underbrace{6}_{2+1+1} + \underbrace{1}_{1+1+1+1} = 15 = B_4.$$
$52 = B_5$ is for a 5-element set. $14$ usually comes from forgetting one of the extreme partitions.""")

# 18
T.single(2, ["equivalence"],
    r"An equivalence relation on $\{1, 2, 3, 4, 5, 6\}$ has the classes $\{1, 2, 3\}$, $\{4, 5\}$ and $\{6\}$. The number of ordered pairs in the relation is",
    [r"$14$", r"$10$", r"$8$", r"$36$"],
    r"""Inside a class of size $k$, every ordered pair is related, which gives $k^2$ pairs. So
$$3^2 + 2^2 + 1^2 = 14.$$
$10$ counts unordered pairs including the diagonal. $8$ counts only the off-diagonal ordered pairs. $36$ is all of $A \times A$.""")

# 19
T.single(3, ["equivalence"],
    r"The smallest equivalence relation on $\{1, 2, 3, 4, 5\}$ containing $(1, 2)$ and $(2, 3)$ has how many ordered pairs?",
    [r"$11$", r"$9$", r"$7$", r"$13$"],
    r"""Transitivity forces $1, 2, 3$ into a single block. The partition is $\{1, 2, 3\}, \{4\}, \{5\}$, so the number of pairs is
$$3^2 + 1 + 1 = 11.$$
$9$ is the reflexive–symmetric closure: $5$ diagonal pairs plus $(1,2), (2,1), (2,3), (3,2)$. It lacks $(1,3)$ and $(3,1)$, so it is not transitive.""")

# 20
T.single(3, ["equivalence"],
    r"The number of equivalence relations on a $5$-element set having **exactly two** equivalence classes is",
    [r"$15$", r"$30$", r"$16$", r"$10$"],
    r"""This is the number of partitions into $2$ blocks, $S(5, 2) = 2^{5-1} - 1 = 15$. By block sizes:
$$\binom51 + \binom52 = 5 + 10 = 15 \quad (\text{sizes } 4{+}1 \text{ and } 3{+}2).$$
$30 = 2^5 - 2$ counts **ordered** pairs of blocks, so each partition is counted twice. $10 = \binom52$ misses the $4 + 1$ splits.""")

# 21
T.assertion_reason(2, ["equivalence"],
    r"The intersection of two equivalence relations on a set $A$ is an equivalence relation on $A$.",
    r"The union of two equivalence relations on a set $A$ is an equivalence relation on $A$.",
    2,
    r"""**A is true:** the diagonal lies in both relations, so it lies in the intersection. Symmetry and transitivity are checked inside each relation separately.

**R is false:** on $\{1, 2, 3\}$, take the equivalence relations with partitions $\{1,2\}\{3\}$ and $\{1\}\{2,3\}$. Their union contains $(1, 2)$ and $(2, 3)$ but not $(1, 3)$, so it is not transitive.""")

# 22
T.assertion_reason(1, ["equivalence", "congruence"],
    r"The relation $a \,R\, b \iff 5 \mid (a - b)$ is an equivalence relation on $\Z$.",
    r"Every equivalence relation on a set partitions it into pairwise disjoint classes.",
    1,
    r"""**A is true:**
- $5 \mid 0$ (reflexive);
- $5 \mid (a - b) \Rightarrow 5 \mid (b - a)$ (symmetric);
- $a - c = (a - b) + (b - c)$ (transitive).

**R is true:** it is the fundamental theorem on equivalence classes.

But R does not explain A. R is a **consequence** of being an equivalence relation; A is proved by checking the three properties. So the answer is: both true, R not the explanation.""")

# 23
T.single(1, ["congruence"],
    r"Modulo $7$, which of the following integers lies in the same congruence class as $-23$?",
    [r"$47$", r"$23$", r"$2$", r"$16$"],
    r"""By the division algorithm, $-23 = 7(-4) + 5$, so $-23 \in [5]$. Also $47 = 7 \cdot 6 + 5 \in [5]$. Check:
$$47 - (-23) = 70 = 7 \cdot 10.$$
$2$ is the sign slip: $-23 \equiv -2 \equiv 5$, not $2$. $23$ and $16$ are both in $[2]$.""")

# 24
T.single(1, ["congruence"],
    r"How many integers in $\{1, 2, \ldots, 100\}$ belong to the congruence class $[3]$ modulo $7$?",
    [r"$14$", r"$15$", r"$13$", r"$7$"],
    r"""The members are $3, 10, 17, \ldots$, i.e. $3 + 7k$. The largest one $\le 100$ is $94$ (since $101 > 100$). So the count is
$$\frac{94 - 3}{7} + 1 = 14.$$
$13$ is the off-by-one error of forgetting the "$+1$". $15$ wrongly includes $101$.""")

# 25
T.single(3, ["congruence"],
    r"On $\Z$, define $a \,R\, b \iff 3 \mid (a + 2b)$. Then $R$ is",
    [r"an equivalence relation with exactly $3$ equivalence classes",
     r"symmetric but not reflexive",
     r"reflexive and symmetric but not transitive",
     r"an equivalence relation with infinitely many equivalence classes"],
    r"""Rewrite the condition:
$$a + 2b = (a - b) + 3b,$$
so $3 \mid (a + 2b) \iff 3 \mid (a - b) \iff a \equiv b \pmod 3$.

So $R$ **is** congruence modulo $3$: an equivalence relation with classes $[0], [1], [2]$.

"Symmetric but not reflexive" is true of $3 \mid (a + b)$, which fails at $a = b = 1$. Here $a + 2a = 3a$ is always divisible by $3$.""")

# 26
T.assertion_reason(2, ["congruence"],
    r"If $2a \equiv 2b \pmod 6$, then $a \equiv b \pmod 6$.",
    r"If $a \equiv b \pmod n$ and $c \equiv d \pmod n$, then $ac \equiv bd \pmod n$.",
    3,
    r"""**A is false:** $a = 0$, $b = 3$ gives $2a = 0 \equiv 6 = 2b \pmod 6$, but $0 \not\equiv 3 \pmod 6$. Cancelling $2$ is allowed only modulo $6/\gcd(2, 6) = 3$.

**R is true:** congruence is compatible with multiplication, since $ac - bd = a(c - d) + d(a - b)$.

Multiplying congruences is always valid; cancelling is not. So A is false and R is true.""")

# 27
T.statements(2, ["congruence"],
    r"Let $n \ge 2$. Consider the following statements:",
    [r"The congruence classes modulo $n$ form a partition of $\Z$ into exactly $n$ classes.",
     r"If $a \equiv b \pmod n$ and $c \equiv d \pmod n$, then $a + c \equiv b + d \pmod n$.",
     r"If $ac \equiv bc \pmod n$ and $c \not\equiv 0 \pmod n$, then $a \equiv b \pmod n$."],
    [r"1 and 2 only", r"1, 2 and 3", r"2 and 3 only", r"1 and 3 only"],
    r"""1. **True:** by the division algorithm, every integer is in exactly one of $[0], [1], \ldots, [n-1]$.

2. **True:** $(a + c) - (b + d) = (a - b) + (c - d)$.

3. **False** in general: $3 \cdot 2 \equiv 1 \cdot 2 \pmod 4$ (since $6 - 2 = 4$), yet $3 \not\equiv 1 \pmod 4$. Cancellation needs $\gcd(c, n) = 1$.""")

# 28
T.single(2, ["partial-order"],
    r"Which of the following relations is a partial order?",
    [r"divisibility $a \mid b$ on $\N = \{1, 2, 3, \ldots\}$",
     r"divisibility $a \mid b$ on $\Z \setminus \{0\}$",
     r"$a < b$ on $\R$",
     r"$a \,R\, b \iff a \le b + 1$ on $\Z$"],
    r"""A partial order must be reflexive, antisymmetric and transitive.

- $\mid$ on $\N$: $a \mid a$; $a \mid b$ and $b \mid a$ give $a = b$ for positive integers; and $\mid$ is transitive. **A partial order.**
- $\mid$ on $\Z \setminus \{0\}$: $2 \mid -2$ and $-2 \mid 2$, but $2 \ne -2$. Not antisymmetric.
- $<$ on $\R$: not reflexive (it is a strict order).
- $a \le b + 1$: $1 \,R\, 2$ and $2 \,R\, 1$. Not antisymmetric (and not transitive: $2 \,R\, 1$, $1 \,R\, 0$, but not $2 \,R\, 0$).""")

# 29
T.single(3, ["partial-order"],
    r"Consider $S = \{2, 3, 4, 6, 8, 12\}$ partially ordered by divisibility. Which statement is true?",
    [r"$8$ and $12$ are maximal elements, and $S$ has no greatest element",
     r"$12$ is the greatest element of $S$",
     r"$2$ is the least element of $S$",
     r"$S$ has exactly one maximal element and exactly one minimal element"],
    r"""- **Maximal:** nothing in $S$ is a proper multiple of $8$ or of $12$, so both are maximal. Since $8 \nmid 12$, $12$ is not greatest, and there is **no greatest element**.
- **Minimal:** $2$ and $3$ (nothing else in $S$ divides them). Since $2 \nmid 3$, there is no least element.

"$12$ is greatest" is the trap of taking the largest number. A greatest element must lie above **every** element.""")

# 30
T.match(3, ["partial-order"],
    r"Match each poset with its description. ($\N = \{1, 2, 3, \ldots\}$.)",
    [r"A. $(\N, \mid)$", r"B. $(\mathcal P(\{1, 2, 3\}), \subseteq)$", r"C. $(\Z, \le)$", r"D. $(\{2, 3, 4, 5, 6\}, \mid)$"],
    [r"1. a total order with no least element",
     r"2. not total; has a least and a greatest element",
     r"3. not total; has a least element but no greatest element",
     r"4. not total; has neither a least nor a greatest element"],
    [r"A-3, B-2, C-1, D-4", r"A-2, B-3, C-1, D-4", r"A-3, B-2, C-4, D-1", r"A-1, B-2, C-3, D-4"],
    r"""- **A:** $2$ and $3$ are incomparable, so the order is not total. $1$ divides everything, so $1$ is least. No $n$ is divisible by $2n$, so there is no greatest element. **3.**
- **B:** $\{1\}$ and $\{2\}$ are incomparable. $\varnothing$ is least and $\{1, 2, 3\}$ is greatest. **2.**
- **C:** any two integers are comparable, and there is no smallest integer. **1.**
- **D:** $2$ and $3$ are incomparable. Nothing divides all of $2, 3, 5$, and nothing is a multiple of all of $4, 5, 6$ in the set. **4.**

Key: A-3, B-2, C-1, D-4.""")


def check():
    import sympy as sp
    from itertools import product, combinations, chain
    from sympy.functions.combinatorial.numbers import bell, stirling

    def subsets(s):
        s = list(s)
        return [frozenset(c) for c in chain.from_iterable(combinations(s, k) for k in range(len(s) + 1))]

    # q1
    U = set(range(1, 7)); A = {1, 2, 3, 4}; B = {3, 4, 5}
    assert U - (A | B) == {6}
    assert (U - A) & (U - B) == {6} and (U - A) | (U - B) == {1, 2, 5, 6}
    # q2: build a Venn diagram with these counts (regions non-negative)
    a, b, c, ab, bc, ac, abc = 45, 40, 35, 15, 12, 10, 5
    regions = [abc, ab - abc, bc - abc, ac - abc, a - ab - ac + abc, b - ab - bc + abc, c - bc - ac + abc]
    assert all(r >= 0 for r in regions)
    eq(100 - sum(regions), 12, "q2"); eq(100 - (a + b + c - ab - bc - ac), 17, "q2d")
    # q3: brute force over subsets of {1,2,3}
    X = subsets({1, 2, 3})
    for A_, B_ in product(X, X):
        lhs = set(subsets(A_)) | set(subsets(B_)); rhs = set(subsets(A_ | B_))
        assert (lhs == rhs) == (A_ <= B_ or B_ <= A_), "q3"
        assert set(subsets(A_ & B_)) == set(subsets(A_)) & set(subsets(B_))
    # distractors: A=B not necessary; disjoint not sufficient
    assert set(subsets({1})) | set(subsets({1, 2})) == set(subsets({1, 2}))
    assert set(subsets({1})) | set(subsets({2})) != set(subsets({1, 2}))
    # q4
    assert {1, 2, 3, 4} ^ {3, 4, 5, 6} == {1, 2, 5, 6}
    # q5: construct sets with these sizes
    A5 = set(range(10)); B5 = set(range(6, 21))
    assert len(A5) == 10 and len(B5) == 15 and len(A5 & B5) == 4
    eq(len(A5 ^ B5), 17, "q5"); eq(len(A5 | B5), 21, "q5d")
    # q6: brute force identities over a 3-element universe
    U6 = frozenset({1, 2, 3}); S6 = subsets(U6)
    union_fails = False
    for A_, B_, C_ in product(S6, S6, S6):
        assert A_ & (B_ ^ C_) == (A_ & B_) ^ (A_ & C_)
        assert A_ ^ (B_ ^ C_) == (A_ ^ B_) ^ C_
        assert A_ ^ (U6 - A_) == U6
        if A_ | (B_ ^ C_) != (A_ | B_) ^ (A_ | C_):
            union_fails = True
    assert union_fails
    # q7: cancellation over P({1,2,3})
    for A_, B_, C_ in product(S6, S6, S6):
        if A_ ^ B_ == A_ ^ C_:
            assert B_ == C_
        assert A_ ^ frozenset() == A_ and A_ ^ A_ == frozenset()
    assert {1} | {1} == {1} | set()   # union does not cancel
    # q8
    eq(2 ** (3 * 4), 4096, "q8"); eq(4 ** 3, 64, "q8d")
    # q9
    S4 = subsets({1, 2})
    for A_, B_, C_ in product(S4, S4, S4):
        cart = lambda P, Q: {(p, q) for p in P for q in Q}
        assert cart(A_, B_ | C_) == cart(A_, B_) | cart(A_, C_)
    assert {(1, 1), (2, 2)} != {(p, q) for p in {1, 2} for q in {1, 2}}
    for A_, B_ in product(S4, S4):
        if A_ and B_ and {(p, q) for p in A_ for q in B_} == {(p, q) for p in B_ for q in A_}:
            assert A_ == B_
    # q10
    R10 = [(x, y) for x in range(1, 20) for y in range(1, 20) if 2 * x + y == 10]
    assert {x for x, _ in R10} == {1, 2, 3, 4} and {y for _, y in R10} == {2, 4, 6, 8}
    # q11
    R = {(1, 2), (2, 3), (3, 1), (1, 3)}
    RR = {(x, w) for (x, y) in R for (z, w) in R if y == z}
    assert RR == {(1, 1), (1, 3), (2, 1), (3, 2), (3, 3)}, RR
    assert not RR <= R

    # brute-force relation counts on small sets
    def rels(n):
        pairs = list(product(range(n), repeat=2))
        for bits in range(2 ** len(pairs)):
            yield frozenset(p for i, p in enumerate(pairs) if bits >> i & 1)

    def refl(r, n): return all((i, i) in r for i in range(n))
    def sym(r): return all((b, a) in r for a, b in r)
    def anti(r): return all(a == b or (b, a) not in r for a, b in r)
    def trans(r): return all((a, d) in r for a, b in r for c, d in r if b == c)

    all3 = list(rels(3))
    eq(len(all3), 512, "q16A")
    eq(sum(refl(r, 3) and sym(r) for r in all3), 8, "q16B")
    eq(sum(refl(r, 3) and sym(r) and trans(r) for r in all3), 5, "q16C")
    eq(sum(refl(r, 3) and anti(r) and trans(r) for r in all3), 19, "q16D")
    eq(sum(anti(r) for r in all3), 216, "q15")
    eq(sum(anti(r) and not any(a == b for a, b in r) for r in all3), 27, "q15d")
    eq(sum(refl(r, 3) for r in all3), 64, "n3refl"); eq(sum(sym(r) for r in all3), 64, "n3sym")
    eq(sum(refl(r, 3) and anti(r) and trans(r) and all((a, b) in r or (b, a) in r for a in range(3) for b in range(3)) for r in all3), 6, "n3total")
    eq(sum(refl(r, 2) and anti(r) and trans(r) for r in rels(2)), 3, "n2po")
    all4 = list(rels(4))
    eq(len(all4), 65536, "n4all")
    eq(sum(refl(r, 4) for r in all4), 4096, "q12")
    eq(sum(sym(r) for r in all4), 1024, "q12d")
    eq(sum(refl(r, 4) and sym(r) for r in all4), 64, "n4rs")
    eq(sum(anti(r) for r in all4), 11664, "n4anti")
    eq(sum(refl(r, 4) and sym(r) and trans(r) for r in all4), 15, "q17")
    eq(sum(refl(r, 4) and anti(r) and trans(r) for r in all4), 219, "n4po")
    eq(bell(4), 15, "q17b"); eq(bell(5), 52, "q17d")
    assert [bell(k) for k in range(1, 7)] == [1, 2, 5, 15, 52, 203]
    # q13
    R13 = lambda a, b: abs(a - b) <= 1
    rng = range(-5, 6)
    assert all(R13(a, a) for a in rng) and all(R13(b, a) for a in rng for b in rng if R13(a, b))
    assert R13(0, 1) and R13(1, 2) and not R13(0, 2)
    # q14: empty relation on {0} is symmetric and transitive, not reflexive
    assert sym(frozenset()) and trans(frozenset()) and not refl(frozenset(), 1)
    for r in all3:   # R: aRb => aRa for symmetric transitive r
        if sym(r) and trans(r):
            assert all((a, a) in r for a, b in r)
    # q18
    eq(3**2 + 2**2 + 1**2, 14, "q18")
    blocks = [{1, 2, 3}, {4, 5}, {6}]
    E = {(a, b) for blk in blocks for a in blk for b in blk}
    eq(len(E), 14, "q18b"); eq(len({(a, b) for (a, b) in E if a <= b}), 10, "q18d")
    # q19: smallest equivalence containing (1,2),(2,3) on {0..4} (0-indexed: (0,1),(1,2))
    gens = {(0, 1), (1, 2)}
    r = set(gens) | {(i, i) for i in range(5)}
    while True:
        new = r | {(b, a) for a, b in r} | {(a, d) for a, b in r for c, d in r if b == c}
        if new == r: break
        r = new
    eq(len(r), 11, "q19")
    rs = set(gens) | {(i, i) for i in range(5)} | {(b, a) for a, b in gens}
    eq(len(rs), 9, "q19d")
    # q20: count partitions of a 5-set into 2 blocks by brute force
    from sympy.utilities.iterables import multiset_partitions
    parts5 = list(multiset_partitions(list(range(5))))
    eq(len(parts5), 52, "B5")
    eq(sum(len(p) == 2 for p in parts5), 15, "q20"); eq(stirling(5, 2), 15, "q20b")
    eq(2**5 - 2, 30, "q20d")
    # q21: intersection of equivalences on 3-set is equivalence; union can fail
    E3 = [r for r in all3 if refl(r, 3) and sym(r) and trans(r)]
    for r1, r2 in product(E3, E3):
        i = r1 & r2
        assert refl(i, 3) and sym(i) and trans(i)
    assert any(not trans(r1 | r2) for r1, r2 in product(E3, E3))
    # q22: congruence mod 5 equivalence on a window
    w = range(-12, 13)
    R5 = lambda a, b: (a - b) % 5 == 0
    assert all(R5(a, a) for a in w)
    assert all(R5(c, a) for a in w for c in w if R5(a, c))
    assert all(R5(a, c) for a in w for b in w for c in w if R5(a, b) and R5(b, c))
    # q23
    eq(sp.Mod(-23, 7), 5, "q23"); eq(sp.Mod(47, 7), 5, "q23b")
    for d in (23, 2, 16):
        assert sp.Mod(d, 7) != 5
    # q24
    eq(len([k for k in range(1, 101) if k % 7 == 3]), 14, "q24")
    # q25
    w = range(-15, 16)
    R25 = lambda a, b: (a + 2 * b) % 3 == 0
    assert all(R25(a, b) == ((a - b) % 3 == 0) for a in w for b in w)
    eq(len({a % 3 for a in w}), 3, "q25")
    assert not ((1 + 1) % 3 == 0)   # 3 | (a+b) not reflexive
    # q26
    assert (2 * 0 - 2 * 3) % 6 == 0 and (0 - 3) % 6 != 0
    for a_, b_, c_, d_ in product(range(-6, 7), repeat=4):
        if (a_ - b_) % 6 == 0 and (c_ - d_) % 6 == 0:
            assert (a_ * c_ - b_ * d_) % 6 == 0
    # q27
    assert (3 * 2 - 1 * 2) % 4 == 0 and (3 - 1) % 4 != 0 and 2 % 4 != 0
    for n in range(2, 9):
        assert {a % n for a in range(-30, 30)} == set(range(n))
    # q28
    Np = range(1, 25)
    div = lambda a, b: b % a == 0
    assert all(div(a, a) for a in Np)
    assert all(a == b for a in Np for b in Np if div(a, b) and div(b, a))
    assert all(div(a, c) for a in Np for b in Np for c in Np if div(a, b) and div(b, c))
    assert div(2, -2) and div(-2, 2)
    Rq = lambda a, b: a <= b + 1
    assert Rq(1, 2) and Rq(2, 1)
    # q29
    S = [2, 3, 4, 6, 8, 12]
    maximal = [m for m in S if not any(x != m and x % m == 0 for x in S)]
    minimal = [m for m in S if not any(x != m and m % x == 0 for x in S)]
    assert maximal == [8, 12] and minimal == [2, 3]
    assert not any(all(g % x == 0 for x in S) for g in S)
    assert not any(all(x % l == 0 for x in S) for l in S)
    # q30
    D = [2, 3, 4, 5, 6]
    assert not any(all(g % x == 0 for x in D) for g in D) and not any(all(x % l == 0 for x in D) for l in D)
    P3 = subsets({1, 2, 3})
    assert all(frozenset() <= s <= frozenset({1, 2, 3}) for s in P3)
    assert not (frozenset({1}) <= frozenset({2}) or frozenset({2}) <= frozenset({1}))
    assert all(n % 1 == 0 for n in Np) and all((2 * n) % n == 0 and n % (2 * n) != 0 for n in Np)


T.write(check)
