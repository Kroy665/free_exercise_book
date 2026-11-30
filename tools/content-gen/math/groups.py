import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qlib import Topic, eq

T = Topic("math.modalg.groups")

# 1
T.single(1, ["binary-operations", "exam-tips"],
    r"The number of binary operations on a set with $3$ elements is",
    [r"$3^9$", r"$3^6$", r"$9^3$", r"$2^9$"],
    r"""A binary operation is a filling of the $3 \times 3$ table: each of the $9$ cells takes one of $3$ values, so the count is
$$3^{3^2} = 3^9 = 19683.$$
$3^6 = 729$ counts only the **commutative** operations; $9^3$ reverses base and exponent.""")

# 2
T.single(3, ["binary-operations"],
    r"The number of commutative binary operations on a set with $3$ elements is",
    [r"$729$", r"$19683$", r"$27$", r"$81$"],
    r"""A commutative operation is fixed by the cells on and above the diagonal: $\frac{n(n+1)}{2} = 6$ cells for $n = 3$. Each takes $3$ values:
$$3^{6} = 729.$$
$27 = 3^3$ uses $\frac{n(n-1)}{2} = 3$ cells and forgets the diagonal entries $a * a$; $19683 = 3^9$ counts all operations.""")

# 3
T.single(1, ["structures"],
    r"Which of the following is a semigroup but **not** a monoid?",
    [r"The even integers $2\mathbb{Z}$ under multiplication", r"$\mathbb{Z}$ under subtraction",
     r"$\mathbb{Z}$ under multiplication", r"$\mathbb{Z}$ under addition"],
    r"""Multiplication of even integers is closed and associative, but the identity $1$ is not even, so $(2\Z, \times)$ is a semigroup without identity.

- $(\Z, -)$ is not associative: $(1 - 2) - 3 = -4$ but $1 - (2 - 3) = 2$. Only a groupoid.
- $(\Z, \times)$ has identity $1$: a monoid.
- $(\Z, +)$ is a group, hence also a monoid.""")

# 4
T.single(1, ["examples"],
    r"Which of the following is **not** a group?",
    [r"$\mathbb{Z} \setminus \{0\}$ under multiplication", r"$\mathbb{Q} \setminus \{0\}$ under multiplication",
     r"$\mathbb{Z}$ under addition", r"$\{1, -1, i, -i\}$ under multiplication"],
    r"""In $\Z \setminus \{0\}$ the identity is $1$, but $2$ would need the inverse $\frac12 \notin \Z$. So it is only a monoid.

The others are groups: $\Q^*$ contains $1/a$; $\Z$ contains $-a$; $\{1, -1, i, -i\}$ is the group of fourth roots of unity (closed, $i^{-1} = -i$).""")

# 5
T.single(2, ["binary-operations", "exam-tips"],
    r"On $\mathbb{Z}$ define $a * b = a + b - 3$. Then $(\mathbb{Z}, *)$ is a group. Its identity $e$ and the inverse of $5$ are",
    [r"$e = 3$, $5^{-1} = 1$", r"$e = 3$, $5^{-1} = -5$", r"$e = -3$, $5^{-1} = -11$", r"$e = 0$, $5^{-1} = -5$"],
    r"""Identity: $a * e = a + e - 3 = a$ gives $e = 3$.

Inverse: $5 * x = 5 + x - 3 = 3$ gives $x = 1$. In general $a^{-1} = 6 - a$.

Check: $5 * 1 = 5 + 1 - 3 = 3 = e$. The option $-5$ is the inverse under ordinary addition, which uses the wrong identity.""")

# 6
T.single(2, ["examples"],
    r"$G = \mathbb{R} \setminus \{-1\}$ is a group under $a * b = a + b + ab$. The inverse of $2$ in $G$ is",
    [r"$-\dfrac{2}{3}$", r"$-2$", r"$\dfrac12$", r"$-\dfrac12$"],
    r"""The identity is $0$, since $a * 0 = a$. Solve $2 * x = 0$:
$$2 + x + 2x = 0 \;\Rightarrow\; x = -\frac23.$$
In general $a^{-1} = -\frac{a}{1 + a}$. Check: $2 - \frac23 - \frac43 = 0$.

$-2$ is the additive inverse; $\frac12$ is the multiplicative inverse. Neither uses the operation $*$.""")

# 7
T.single(2, ["examples"],
    r"$\mathbb{Q}^+$ is a group under $a * b = \dfrac{ab}{2}$. The inverse of $3$ is",
    [r"$\dfrac43$", r"$\dfrac13$", r"$\dfrac23$", r"$\dfrac34$"],
    r"""Identity: $\frac{ae}{2} = a$ gives $e = 2$.

Inverse of $3$: $\frac{3x}{2} = 2$ gives $x = \frac43$. In general $a^{-1} = \frac4a$.

$\frac13$ assumes the identity is $1$: indeed $3 * \frac13 = \frac12 \ne 2$.""")

# 8
T.single(1, ["zn"],
    r"The order of the group $\mathbb{Z}_{15}^*$ of units modulo $15$ is",
    [r"$8$", r"$14$", r"$7$", r"$10$"],
    r"""$|\Z_{15}^*| = \varphi(15) = \varphi(3)\varphi(5) = 2 \cdot 4 = 8$. The units are $1, 2, 4, 7, 8, 11, 13, 14$.

$14$ counts all non-zero classes, but $3, 5, 6, 9, 10, 12$ share a factor with $15$ and have no inverse.""")

# 9
T.single(2, ["zn"],
    r"The inverse of $7$ in the group $\mathbb{Z}_{15}^*$ (multiplication modulo $15$) is",
    [r"$13$", r"$8$", r"$2$", r"$11$"],
    r"""Find $x$ with $7x \equiv 1 \pmod{15}$:
$$7 \cdot 13 = 91 = 6 \cdot 15 + 1.$$
So $7^{-1} = 13$.

$8$ is the **additive** inverse of $7$ in $\Z_{15}$ ($7 + 8 = 15 \equiv 0$). $7 \cdot 2 = 14$ and $7 \cdot 11 = 77 \equiv 2$, so neither is the inverse.""")

# 10
T.single(2, ["zn"],
    r"For an integer $n \ge 2$, the set $\{1, 2, \dots, n - 1\}$ is a group under multiplication modulo $n$ if and only if",
    [r"$n$ is prime", r"$n$ is odd", r"$n$ is a prime power", r"$n$ is square-free"],
    r"""Every non-zero class must be a unit, i.e. coprime to $n$. That holds exactly when $n$ is prime.

If $n = rs$ with $1 < r, s < n$, then $r \cdot s \equiv 0$, which is outside the set, so closure fails. Counterexamples to the other options: $n = 9$ (odd, a prime power: $3 \cdot 3 \equiv 0$) and $n = 15$ (odd, square-free: $3 \cdot 5 \equiv 0$).""")

# 11
T.single(2, ["order"],
    r"The order of the element $12$ in the group $(\mathbb{Z}_{30}, +)$ is",
    [r"$5$", r"$6$", r"$30$", r"$10$"],
    r"""In $\Z_n$, $o(a) = \dfrac{n}{\gcd(n, a)}$:
$$o(12) = \frac{30}{\gcd(30, 12)} = \frac{30}{6} = 5.$$
Check: $5 \cdot 12 = 60 \equiv 0$, while $12, 24, 6, 18$ are non-zero.

$6$ is the gcd itself, not the order.""")

# 12
T.single(2, ["order"],
    r"In a group, $a$ has order $24$. The order of $a^{18}$ is",
    [r"$4$", r"$6$", r"$8$", r"$12$"],
    r"""$$o(a^k) = \frac{n}{\gcd(n, k)} = \frac{24}{\gcd(24, 18)} = \frac{24}{6} = 4.$$
Check: $(a^{18})^4 = a^{72} = (a^{24})^3 = e$, and $(a^{18})^2 = a^{36} = a^{12} \ne e$.

$6$ is $\gcd(24, 18)$, the divisor, not the quotient.""")

# 13
T.single(2, ["order", "zn"],
    r"The order of $2$ in the group $\mathbb{Z}_{11}^*$ (multiplication modulo $11$) is",
    [r"$10$", r"$5$", r"$2$", r"$11$"],
    r"""Compute powers: $2^2 = 4$ and $2^5 = 32 \equiv -1 \pmod{11}$, so $2^{10} \equiv 1$. Hence $o(2)$ divides $10$. It is not $1$ or $2$ ($2^2 = 4$), and not $5$ ($2^5 \equiv 10 \ne 1$). So $o(2) = 10$.

$11$ is the modulus, not an order: the group $\Z_{11}^*$ has only $10$ elements.""")

# 14
T.single(2, ["order", "examples"],
    r"The order of $A = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ in $GL(2, \mathbb{R})$ is",
    [r"$4$", r"$2$", r"$3$", r"infinite"],
    r"""$$A^2 = \begin{pmatrix}-1&0\\0&-1\end{pmatrix} = -I, \qquad A^4 = (-I)^2 = I.$$
Since $A^2 = -I \ne I$, the order is $4$. Geometrically $A$ is a rotation through $90^\circ$.

The tempting $2$ confuses $A^2 = -I$ with $A^2 = I$.""")

# 15
T.single(3, ["order"],
    r"In $GL(2, \mathbb{R})$ let $A = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ (order $4$) and $B = \begin{pmatrix}0&1\\-1&-1\end{pmatrix}$ (order $3$). The order of $AB$ is",
    [r"infinite", r"$12$", r"$6$", r"$1$"],
    r"""Multiply:
$$AB = \begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\-1&-1\end{pmatrix} = \begin{pmatrix}1&1\\0&1\end{pmatrix}, \qquad (AB)^n = \begin{pmatrix}1&n\\0&1\end{pmatrix} \ne I \text{ for } n \ge 1.$$
So $AB$ has infinite order.

$12 = \operatorname{lcm}(4, 3)$ would be a bound only if $A$ and $B$ commuted; in a non-abelian group $o(ab)$ is not determined by $o(a)$ and $o(b)$.""")

# 16
T.single(3, ["cayley-tables"],
    r"$G = \{e, a, b, c\}$ is a group with identity $e$ and $a^2 = b$. Then $c^2$ equals",
    [r"$b$", r"$e$", r"$a$", r"$c$"],
    r"""$a^2 = b \ne e$, so $o(a) \ne 1, 2$. Order $3$ is impossible in a group of order $4$ (Lagrange), so $o(a) = 4$ and $G = \{e, a, a^2, a^3\}$. Thus $c = a^3$ and
$$c^2 = a^6 = a^2 = b.$$
The answer $e$ would be right in a Klein four-group, but there every square is $e$, contradicting $a^2 = b$.""")

# 17
T.single(1, ["properties"],
    r"In every group $G$, for all $a, b \in G$, $(ab)^{-1}$ equals",
    [r"$b^{-1}a^{-1}$", r"$a^{-1}b^{-1}$", r"$ba$", r"$a^{-1}b$"],
    r"""$(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = e$, and inverses are unique, so
$$(ab)^{-1} = b^{-1}a^{-1}.$$
$a^{-1}b^{-1}$ equals $(ba)^{-1}$; it agrees with $(ab)^{-1}$ only when $ab = ba$. In $GL(2, \R)$ the two differ.""")

# 18
T.single(2, ["examples"],
    r"Which of the following sets of $2 \times 2$ matrices is a group under matrix multiplication?",
    [r"All real matrices with non-zero determinant", r"All real matrices",
     r"All integer matrices with non-zero determinant", r"All real matrices with determinant $0$"],
    r"""$GL(2, \R)$: closed since $\det(AB) = \det A\,\det B \ne 0$; identity $I$; $A^{-1}$ exists and has $\det A^{-1} = 1/\det A \ne 0$.

- All real matrices: the zero matrix (or any singular matrix) has no inverse.
- Integer matrices with $\det \ne 0$: $\begin{pmatrix}2&0\\0&1\end{pmatrix}^{-1} = \begin{pmatrix}1/2&0\\0&1\end{pmatrix}$ is not integral.
- Determinant $0$: $I$ is not in the set, so there is no identity.""")

# 19
T.single(3, ["order"],
    r"Let $G$ be a finite group of even order. The number of elements of order $2$ in $G$ is",
    [r"always odd", r"always even", r"always exactly $1$", r"always $\frac12\lvert G\rvert$"],
    r"""Pair each $x$ with $x^{-1}$. The unpaired elements are those with $x = x^{-1}$, i.e. $x^2 = e$: the identity and the elements of order $2$. The pairs cover an even number of elements and $|G|$ is even, so the unpaired set is even. Removing $e$ leaves an **odd** number of elements of order $2$.

Examples: $\Z_4$ has $1$ ($\{2\}$), the Klein group has $3$, $S_3$ has $3$. So "exactly 1" and "half the group" both fail.""")

# 20
T.single(3, ["order", "exam-tips"],
    r"In a group, an element $a$ satisfies $a^{20} = e$ and $a^{8} = e$. The possible values of $o(a)$ are exactly",
    [r"$1, 2, 4$", r"$4$ only", r"$1, 2, 4, 8$", r"$1, 2, 4, 5, 10, 20$"],
    r"""$a^m = e \iff o(a) \mid m$. So $o(a)$ divides both $20$ and $8$, hence divides $\gcd(20, 8) = 4$: $o(a) \in \{1, 2, 4\}$.

All three occur: $0, 2, 1$ in $(\Z_4, +)$ have orders $1, 2, 4$. "$4$ only" ignores $a = e$ and elements of order $2$; $8$ does not divide $20$.""")

# 21
T.single(1, ["cayley-tables", "examples"],
    r"In the group $\mathbb{Z}_8^* = \{1, 3, 5, 7\}$ under multiplication modulo $8$, each element other than $1$ has order",
    [r"$2$", r"$4$", r"$8$", r"$3$"],
    r"""$3^2 = 9 \equiv 1$, $5^2 = 25 \equiv 1$, $7^2 = 49 \equiv 1 \pmod 8$. So each non-identity element has order $2$: $\Z_8^*$ is a Klein four-group.

$4 = |\Z_8^*|$ is the order of the group, not of its elements. Compare $\Z_5^*$, where $2$ does have order $4$.""")

# 22
T.single(2, ["examples", "cayley-tables"],
    r"Which of the following groups is abelian?",
    [r"$\mathbb{Z}_{10}^*$ under multiplication modulo $10$", r"$GL(2, \mathbb{R})$ under matrix multiplication",
     r"The bijections of $\{1, 2, 3\}$ under composition", r"The invertible upper-triangular $2 \times 2$ real matrices under multiplication"],
    r"""Multiplication of integers mod $10$ is commutative, so $\Z_{10}^* = \{1, 3, 7, 9\}$ is abelian.

The others are non-abelian:
- $GL(2, \R)$ and the upper-triangular group: $\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix} = \begin{pmatrix}2&1\\0&1\end{pmatrix}$, but in the other order the product is $\begin{pmatrix}2&2\\0&1\end{pmatrix}$.
- Bijections of $\{1, 2, 3\}$: swapping $1, 2$ then $2, 3$ differs from the reverse order.""")

# 23 statements
T.statements(2, ["properties"],
    r"Let $G$ be a group and $a, b, c \in G$. Consider the following statements:",
    [r"$G$ has exactly one identity element.",
     r"If $ab = ac$, then $b = c$.",
     r"$(ab)^2 = a^2b^2$ for all $a, b \in G$."],
    [r"1 and 2 only", r"1, 2 and 3", r"2 and 3 only", r"1 only"],
    r"""1. **True.** If $e, e'$ are identities, $e = ee' = e'$.
2. **True.** Multiply on the left by $a^{-1}$ (left cancellation).
3. **False** in general. $(ab)^2 = a^2b^2$ means $abab = aabb$, i.e. $ba = ab$. In $GL(2, \R)$ or the bijections of $\{1, 2, 3\}$ it fails. In fact, if 3 held for all $a, b$, $G$ would be abelian.""")

# 24 statements
T.statements(3, ["structures", "zn", "properties"],
    r"Consider the following statements:",
    [r"A finite semigroup in which both cancellation laws hold is a group.",
     r"$\mathbb{Z}_n$ is a group under multiplication modulo $n$ for every $n \ge 2$.",
     r"If $x^2 = e$ for every element $x$ of a group $G$, then $G$ is abelian."],
    [r"1 and 3 only", r"1, 2 and 3", r"3 only", r"2 and 3 only"],
    r"""1. **True.** In a finite cancellative semigroup, $x \mapsto ax$ is injective, hence onto, so $ax = b$ (and likewise $ya = b$) is solvable; this gives an identity and inverses. Finiteness is essential: $(\N, +)$ is cancellative but not a group.
2. **False.** $0$ has no multiplicative inverse ($0 \cdot x = 0 \ne 1$). Only $\Z_n^*$ is a group.
3. **True.** Each $x = x^{-1}$, so $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$.""")

# 25 match
T.match(2, ["order", "zn"],
    r"Match each element in List I with its order in List II.",
    [r"$4$ in $(\mathbb{Z}_{10}, +)$", r"$3$ in $\mathbb{Z}_7^*$", r"$i$ in $(\mathbb{C}^*, \times)$", r"$\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ in $GL(2, \mathbb{R})$"],
    [r"$2$", r"$4$", r"$5$", r"$6$"],
    [r"A-3, B-4, C-2, D-1", r"A-3, B-2, C-4, D-1", r"A-1, B-4, C-2, D-3", r"A-3, B-4, C-1, D-2"],
    r"""- $4$ in $\Z_{10}$: $\frac{10}{\gcd(10, 4)} = 5$.
- $3$ in $\Z_7^*$: powers $3, 2, 6, 4, 5, 1$, so order $6$.
- $i$: $i^2 = -1$, $i^4 = 1$, order $4$.
- $\operatorname{diag}(1, -1)$: its square is $I$, order $2$.

So A-3, B-4, C-2, D-1.""")

# 26 match
T.match(1, ["structures"],
    r"Match each structure in List I with the highest level it reaches in List II.",
    [r"$(\mathbb{Z}, -)$", r"$(2\mathbb{Z}, \times)$", r"$(\mathbb{Z}, \times)$", r"$(\mathbb{Q} \setminus \{0\}, \times)$"],
    [r"semigroup, not a monoid", r"group", r"groupoid, not a semigroup", r"monoid, not a group"],
    [r"A-3, B-1, C-4, D-2", r"A-1, B-3, C-4, D-2", r"A-3, B-4, C-1, D-2", r"A-3, B-1, C-2, D-4"],
    r"""- $(\Z, -)$: closed, but not associative. Groupoid only (3).
- $(2\Z, \times)$: associative, but $1 \notin 2\Z$. Semigroup, not a monoid (1).
- $(\Z, \times)$: identity $1$, but $2$ has no inverse. Monoid, not a group (4).
- $(\Q^*, \times)$: a group (2).

So A-3, B-1, C-4, D-2.""")

# 27 AR
T.assertion_reason(2, ["properties"],
    r"If every element $x$ of a group $G$ satisfies $x^2 = e$, then $G$ is abelian.",
    r"If $x^2 = e$ for all $x \in G$, then $x = x^{-1}$ for all $x$, so $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$.",
    0,
    r"""Both are true, and R is exactly the proof of A. The key step uses the reversal law $(ab)^{-1} = b^{-1}a^{-1}$ together with $b^{-1} = b$, $a^{-1} = a$. The Klein four-group $\Z_8^*$ is an example.""")

# 28 AR
T.assertion_reason(3, ["zn"],
    r"$\{1, 2, 3, 4, 5\}$ is a group under multiplication modulo $6$.",
    r"The group $\mathbb{Z}_n^*$ of units modulo $n$ has $\varphi(n)$ elements.",
    3,
    r"""A is false: $2 \cdot 3 = 6 \equiv 0 \pmod 6$, which is not in the set, so closure fails (and $2$ has no inverse). The units mod $6$ are only $\{1, 5\}$.

R is true: $\Z_n^*$ consists of the classes coprime to $n$, and there are $\varphi(n)$ of them; here $\varphi(6) = 2$.""")

# 29 AR
T.assertion_reason(3, ["order"],
    r"For any elements $a, b$ of a group, $o(ab) = o(ba)$.",
    r"For any element $a$ of a group, $o(a^{-1}) = o(a)$.",
    1,
    r"""Both are true, but R does not explain A.

A: $ba = a^{-1}(ab)a$ is a conjugate of $ab$, and $(a^{-1}xa)^m = a^{-1}x^ma$, which is $e$ exactly when $x^m = e$. So conjugates have equal orders.

R: $(a^{-1})^m = (a^m)^{-1} = e \iff a^m = e$. True, but $ba$ is not the inverse of $ab$ (that is $b^{-1}a^{-1}$), so R does not give A.""")

# 30 AR
T.assertion_reason(1, ["examples"],
    r"The set $\{1, -1, i, -i\}$ is a group under multiplication.",
    r"The $n$th roots of unity form a group under addition.",
    2,
    r"""A is true: these are the fourth roots of unity, closed under multiplication, with identity $1$ and $i^{-1} = -i$.

R is false: $1 + 1 = 2$ is not a root of unity, so the set is not closed under addition. The roots of unity form a group under **multiplication**.""")


# ---------------------------------------------------------------- checks
def check():
    import sympy as sp
    from itertools import product as cart
    from math import gcd
    from sympy.combinatorics import Permutation, PermutationGroup
    from sympy.combinatorics.named_groups import SymmetricGroup, DihedralGroup, CyclicGroup

    # generic finite group helpers on a Cayley table
    def is_group(elems, op):
        E = list(elems)
        for a, b in cart(E, E):
            if op(a, b) not in E: return False
        for a, b, c in cart(E, E, E):
            if op(op(a, b), c) != op(a, op(b, c)): return False
        ids = [e for e in E if all(op(e, a) == a and op(a, e) == a for a in E)]
        if len(ids) != 1: return False
        e = ids[0]
        return all(any(op(a, b) == e and op(b, a) == e for b in E) for a in E)

    def identity(elems, op):
        return next(e for e in elems if all(op(e, a) == a and op(a, e) == a for a in elems))

    def order(a, elems, op):
        e = identity(elems, op); x, k = a, 1
        while x != e:
            x = op(x, a); k += 1
        return k

    # q1, q2: brute force on a 3-set (and 2-set) by enumerating tables
    S = range(3)
    cells = list(cart(S, S))
    tables = list(cart(S, repeat=9))
    eq(len(tables), 3**9, "q1"); eq(3**9, 19683, "q1v")
    comm = [t for t in tables if all(t[3 * a + b] == t[3 * b + a] for a, b in cells)]
    eq(len(comm), 729, "q2"); eq(3**6, 729, "q2v")
    t2 = list(cart(range(2), repeat=4))
    eq(len(t2), 16, "notes n=2"); eq(len([t for t in t2 if t[1] == t[2]]), 8, "notes n=2 comm")

    # q3 / q26: structures on finite windows
    assert (1 - 2) - 3 != 1 - (2 - 3)                                  # Z,- not associative
    evens = range(-20, 21, 2)
    assert all((a * b) % 2 == 0 for a in evens for b in evens)          # 2Z closed under x
    assert not any(all(e * a == a for a in evens) for e in evens)       # no identity in 2Z
    assert all(1 * a == a for a in range(-9, 10)) and sp.Rational(1, 2) not in sp.Integers  # Z,x monoid; 2 no inverse
    # q4: 2 has no inverse in Z\{0}; others closed with inverses
    assert not any(2 * x == 1 for x in range(-50, 51) if x)
    U4 = [1, -1, sp.I, -sp.I]
    assert is_group(U4, lambda a, b: sp.expand(a * b))

    # q5: a*b = a+b-3
    op5 = lambda a, b: a + b - 3
    assert all(op5(a, 3) == a == op5(3, a) for a in range(-20, 20))
    eq(op5(5, 1), 3, "q5"); assert op5(5, -5) != 3 and op5(5, -11) != 3
    a_, b_, c_ = sp.symbols("a b c")
    eq(op5(op5(a_, b_), c_) - op5(a_, op5(b_, c_)), 0, "q5 assoc")
    # q6
    op6 = lambda a, b: a + b + a * b
    eq(op6(a_, 0), a_, "q6 id"); eq(op6(2, sp.Rational(-2, 3)), 0, "q6")
    eq(sp.expand(op6(op6(a_, b_), c_) - op6(a_, op6(b_, c_))), 0, "q6 assoc")
    eq(sp.factor(1 + op6(a_, b_)), (1 + a_) * (1 + b_), "q6 notes")
    for d in [-2, sp.Rational(1, 2), sp.Rational(-1, 2)]:
        assert op6(2, d) != 0
    # q7
    op7 = lambda a, b: a * b / 2
    eq(op7(a_, 2), a_, "q7 id"); eq(op7(3, sp.Rational(4, 3)), 2, "q7")
    for d in [sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(3, 4)]:
        assert op7(3, d) != 2

    # q8, q9: Z_15^*
    U15 = [a for a in range(1, 15) if gcd(a, 15) == 1]
    eq(len(U15), sp.totient(15), "q8"); eq(sp.totient(15), 8, "q8v")
    assert U15 == [1, 2, 4, 7, 8, 11, 13, 14]
    m15 = lambda a, b: a * b % 15
    assert is_group(U15, m15)
    eq(sp.mod_inverse(7, 15), 13, "q9")
    assert (7 + 8) % 15 == 0 and m15(7, 2) != 1 and m15(7, 11) != 1
    # notes table of phi
    for n, units in [(5, [1, 2, 3, 4]), (8, [1, 3, 5, 7]), (10, [1, 3, 7, 9]), (12, [1, 5, 7, 11])]:
        assert [a for a in range(1, n) if gcd(a, n) == 1] == units and sp.totient(n) == 4

    # q10: {1..n-1} group mod n iff n prime; counterexamples 9, 15
    for n in range(2, 40):
        g = is_group(list(range(1, n)), lambda a, b, n=n: a * b % n)
        assert g == sp.isprime(n), n
    assert not sp.isprime(9) and not sp.isprime(15) and 9 % 2 and 15 % 2

    # q11: order of 12 in Z_30 by brute force
    add30 = lambda a, b: (a + b) % 30
    eq(order(12, list(range(30)), add30), 5, "q11"); eq(30 // gcd(30, 12), 5, "q11f")
    # q12: o(a^18) with o(a)=24, inside Z_24 (a = 1)
    add24 = lambda a, b: (a + b) % 24
    eq(order(18 % 24, list(range(24)), add24), 4, "q12")
    # general formula o(a^k) = n/gcd(n,k), checked in Z_n
    for n in range(1, 30):
        for k in range(n):
            assert order(k, list(range(n)), lambda a, b, n=n: (a + b) % n) == n // gcd(n, k)
    # q13
    eq(sp.n_order(2, 11), 10, "q13")
    U11 = list(range(1, 11))
    eq(order(2, U11, lambda a, b: a * b % 11), 10, "q13b")
    # q14, q15
    A = sp.Matrix([[0, -1], [1, 0]]); B = sp.Matrix([[0, 1], [-1, -1]]); I2 = sp.eye(2)
    assert A**2 == -I2 and A**4 == I2 and A**2 != I2 and A**3 != I2
    assert B**3 == I2 and B != I2 and B**2 != I2
    eq((A * B - sp.Matrix([[1, 1], [0, 1]])).norm(), 0, "q15")
    n = sp.Symbol("n", integer=True, positive=True)
    M = sp.Matrix([[1, 1], [0, 1]])
    for k in range(1, 30):
        assert M**k == sp.Matrix([[1, k], [0, 1]]) and M**k != I2
    # notes: B*A also of infinite order (o(ab)=o(ba))
    assert all((B * A)**k != I2 for k in range(1, 30))

    # q16: all group tables on {e,a,b,c} with a^2=b -> c^2=b (brute force)
    E4 = [0, 1, 2, 3]  # e,a,b,c
    found = 0
    from itertools import permutations
    # enumerate Latin squares with identity 0 in row/col 0
    rows = [list(p) for p in permutations(E4)]
    for r1 in rows:
        if r1[0] != 1: continue
        for r2 in rows:
            if r2[0] != 2: continue
            for r3 in rows:
                if r3[0] != 3: continue
                tab = [E4, r1, r2, r3]
                if any(len({tab[i][j] for i in E4}) != 4 for j in E4): continue
                op = lambda x, y, tab=tab: tab[x][y]
                if not is_group(E4, op) or op(1, 1) != 2: continue
                found += 1
                eq(op(3, 3), 2, "q16")
    assert found >= 1

    # q17: reversal law vs a^{-1}b^{-1} in GL(2,R)
    P = sp.Matrix([[1, 1], [0, 1]]); Q = sp.Matrix([[1, 0], [1, 1]])
    assert (P * Q).inv() == Q.inv() * P.inv() and (P * Q).inv() != P.inv() * Q.inv()
    assert P * Q == sp.Matrix([[2, 1], [1, 1]]) and Q * P == sp.Matrix([[1, 1], [1, 2]])

    # q18
    D = sp.Matrix([[2, 0], [0, 1]])
    assert D.det() != 0 and D.inv()[0, 0] == sp.Rational(1, 2)
    assert sp.zeros(2).det() == 0 and sp.eye(2).det() != 0
    eq((A * B).det(), A.det() * B.det(), "q18 det")

    # q19: elements of order 2 in groups of even order (sympy permutation groups)
    def count_order2(G):
        return sum(1 for g in G.elements if g.order() == 2)
    V = PermutationGroup([Permutation([1, 0, 3, 2]), Permutation([2, 3, 0, 1])])
    tests = [CyclicGroup(4), V, SymmetricGroup(3), CyclicGroup(6), DihedralGroup(4), SymmetricGroup(4), DihedralGroup(6)]
    Q8 = PermutationGroup([Permutation([[0, 1, 2, 3], [4, 5, 6, 7]]), Permutation([[0, 4, 2, 6], [1, 7, 3, 5]])])
    assert Q8.order() == 8 and not Q8.is_abelian
    tests.append(Q8)
    for G in tests:
        assert G.order() % 2 == 0 and count_order2(G) % 2 == 1, G
    eq(count_order2(CyclicGroup(4)), 1, "q19 Z4"); eq(count_order2(V), 3, "q19 V"); eq(count_order2(SymmetricGroup(3)), 3, "q19 S3")
    assert count_order2(V) != 1 and count_order2(CyclicGroup(4)) != 2

    # q20
    eq(gcd(20, 8), 4, "q20")
    poss = {d for d in range(1, 41) if 20 % d == 0 and 8 % d == 0}
    assert poss == {1, 2, 4}
    add4 = lambda a, b: (a + b) % 4
    assert {order(x, E4, add4) for x in E4} == {1, 2, 4}

    # q21: Z_8^* Klein
    U8 = [1, 3, 5, 7]; m8 = lambda a, b: a * b % 8
    assert is_group(U8, m8) and all(order(x, U8, m8) == 2 for x in [3, 5, 7])
    U5 = [1, 2, 3, 4]; m5 = lambda a, b: a * b % 5
    assert is_group(U5, m5) and order(2, U5, m5) == 4
    # notes Cayley tables
    assert [[m5(a, b) for b in U5] for a in U5] == [[1, 2, 3, 4], [2, 4, 1, 3], [3, 1, 4, 2], [4, 3, 2, 1]]
    assert [[m8(a, b) for b in U8] for a in U8] == [[1, 3, 5, 7], [3, 1, 7, 5], [5, 7, 1, 3], [7, 5, 3, 1]]

    # q22
    U10 = [1, 3, 7, 9]; m10 = lambda a, b: a * b % 10
    assert is_group(U10, m10) and all(m10(a, b) == m10(b, a) for a in U10 for b in U10)
    assert not SymmetricGroup(3).is_abelian
    T1 = sp.Matrix([[1, 1], [0, 1]]); T2 = sp.Matrix([[2, 0], [0, 1]])
    assert T1 * T2 == sp.Matrix([[2, 1], [0, 1]]) and T2 * T1 == sp.Matrix([[2, 2], [0, 1]])

    # q23: statements 1,2 true in every group (brute-force small groups), 3 fails in S3
    for G in [SymmetricGroup(3), DihedralGroup(4), Q8]:
        els = G.elements
        for x, y, z in cart(els, els, els):
            if x * y == x * z: assert y == z
    S3 = SymmetricGroup(3).elements
    assert any((x * y)**2 != x**2 * y**2 for x in S3 for y in S3)
    # (ab)^2 = a^2 b^2 for all a,b <=> abelian (checked on small groups)
    for G in tests:
        hold = all((x * y)**2 == x**2 * y**2 for x in G.elements for y in G.elements)
        assert hold == G.is_abelian

    # q24 (1): every cancellative semigroup on a 2- or 3-set is a group (brute force over all tables)
    for k in (2, 3):
        Sk = list(range(k))
        for t in cart(Sk, repeat=k * k):
            op = lambda x, y, t=t, k=k: t[k * x + y]
            if any(op(op(x, y), z) != op(x, op(y, z)) for x, y, z in cart(Sk, Sk, Sk)): continue
            left = all(len({op(a, x) for x in Sk}) == k for a in Sk)
            right = all(len({op(x, a) for x in Sk}) == k for a in Sk)
            if left and right:
                assert is_group(Sk, op), t
    # (2) Z_n under x mod n is not a group (0 has no inverse)
    for n in range(2, 12):
        assert not is_group(list(range(n)), lambda a, b, n=n: a * b % n)
    # (3) x^2=e for all => abelian: every group of exponent 2 among the tests is abelian
    for G in tests + [PermutationGroup([Permutation([1, 0, 3, 2, 5, 4]), Permutation([2, 3, 0, 1, 4, 5]), Permutation([0, 1, 2, 3, 5, 4])])]:
        if all(g.order() <= 2 for g in G.elements):
            assert G.is_abelian

    # q25
    right25 = [2, 4, 5, 6]
    key25 = {"A": 3, "B": 4, "C": 2, "D": 1}
    m7 = lambda a, b: a * b % 7
    Dm = sp.Matrix([[1, 0], [0, -1]])
    vals = [order(4, list(range(10)), lambda a, b: (a + b) % 10), order(3, list(range(1, 7)), m7),
            next(k for k in range(1, 10) if sp.I**k == 1), next(k for k in range(1, 10) if Dm**k == I2)]
    for lab, v in zip("ABCD", vals):
        eq(right25[key25[lab] - 1], v, "q25" + lab)

    # q26: levels (Z,-) groupoid; (2Z,x) semigroup; (Z,x) monoid; Q* group (Q* via finite test impossible: algebraic facts)
    right26 = ["semigroup", "group", "groupoid", "monoid"]
    key26 = {"A": 3, "B": 1, "C": 4, "D": 2}
    assert [right26[key26[x] - 1] for x in "ABCD"] == ["groupoid", "semigroup", "monoid", "group"]
    q_ = sp.Rational(-3, 7); eq(q_ * (1 / q_), 1, "q26 Q* inverse")

    # q27: covered by q24(3) check; also Klein group explicitly
    assert all(m8(x, x) == 1 for x in U8) and all(m8(a, b) == m8(b, a) for a in U8 for b in U8)
    # q28
    m6 = lambda a, b: a * b % 6
    assert m6(2, 3) == 0 and not is_group([1, 2, 3, 4, 5], m6)
    assert [a for a in range(1, 6) if gcd(a, 6) == 1] == [1, 5] and sp.totient(6) == 2
    for n in range(2, 40):
        eq(len([a for a in range(1, n) if gcd(a, n) == 1]), sp.totient(n), f"q28 phi{n}")
    # q29: o(ab)=o(ba), o(a^-1)=o(a) in non-abelian groups
    for G in [SymmetricGroup(4), DihedralGroup(6), Q8]:
        els = G.elements
        for x in els:
            assert (~x).order() == x.order()
            for y in els:
                assert (x * y).order() == (y * x).order()
    # ba is not in general (ab)^{-1}
    assert any(y * x != ~(x * y) for x in S3 for y in S3)
    # q30
    assert is_group(U4, lambda a, b: sp.expand(a * b))
    assert sp.expand((1 + 1)**4) != 1  # 1+1=2 is not a root of unity


T.write(check)
