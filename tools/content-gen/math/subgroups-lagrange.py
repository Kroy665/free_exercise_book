import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qlib import Topic, eq

T = Topic("math.modalg.subgroups-lagrange")

# ---------------------------------------------------------------- easy singles
T.single(1, ["subgroups", "subgroup-tests"],
    r"Which of the following is a subgroup of $(\Z, +)$?",
    [r"$5\Z = \{5k : k \in \Z\}$",
     r"$\N = \{1, 2, 3, \dots\}$",
     r"the set of odd integers",
     r"$\{0, 1, -1\}$"],
    r"""By the one-step test, $5k - 5l = 5(k - l) \in 5\Z$, and $5\Z$ is nonempty, so $5\Z \le \Z$.

- $\N$ is closed under $+$ but has no $0$ and no inverses (closure suffices only for **finite** sets).
- The odd integers do not contain $0$.
- $\{0, 1, -1\}$ is not closed: $1 + 1 = 2$.""")

T.single(1, ["cosets", "subgroups-z-zn"],
    r"The index $[\Z : 6\Z]$ is",
    [r"$6$", r"infinite", r"$3$", r"$12$"],
    r"""The cosets of $6\Z$ in $\Z$ are the residue classes
$$6\Z,\ 1 + 6\Z,\ 2 + 6\Z,\ \dots,\ 5 + 6\Z,$$
so there are exactly $6$ of them: $[\Z : 6\Z] = 6$.

Both groups are infinite, but the index is still finite; "infinite" confuses the order of $6\Z$ with its index.""")

T.single(1, ["lagrange"],
    r"Which of the following can **not** be the order of an element of a group of order $15$?",
    [r"$6$", r"$3$", r"$5$", r"$15$"],
    r"""By Lagrange, the order of every element divides $\lvert G\rvert = 15$. The divisors of 15 are $1, 3, 5, 15$.
$$6 \nmid 15,$$
so no element has order $6$. (In fact every group of order 15 is cyclic, so $3$, $5$ and $15$ all occur.)""")

T.single(1, ["lagrange"],
    r"The remainder when $3^{100}$ is divided by $7$ is",
    [r"$4$", r"$1$", r"$3$", r"$2$"],
    r"""By Fermat's little theorem, $3^6 \equiv 1 \pmod 7$. Since $100 = 6\cdot 16 + 4$,
$$3^{100} = (3^6)^{16}\cdot 3^4 \equiv 3^4 = 81 = 7\cdot 11 + 4 \equiv 4 \pmod 7.$$
The answer $1$ comes from wrongly assuming $6 \mid 100$; $3$ from reducing the exponent mod $7$ instead of mod $6$.""")

T.single(1, ["cosets", "lagrange"],
    r"The number of distinct cosets of $H = \{0, 4, 8\}$ in $\Z_{12}$ is",
    [r"$4$", r"$3$", r"$12$", r"$8$"],
    r"""$H = \langle 4\rangle$ has order $3$, so by Lagrange
$$[\Z_{12} : H] = \frac{12}{3} = 4.$$
The cosets are $H$, $1 + H = \{1, 5, 9\}$, $2 + H = \{2, 6, 10\}$, $3 + H = \{3, 7, 11\}$.

$3$ is the order of $H$, not its index.""")

T.single(1, ["cosets"],
    r"Let $H$ be a subgroup of a group $G$ and $a, b \in G$. Then $aH = bH$ if and only if",
    [r"$a^{-1}b \in H$", r"$ab^{-1} \in H$", r"$ab \in H$", r"$a \in H$ and $b \in H$"],
    r"""$aH = bH \iff H = a^{-1}bH \iff a^{-1}b \in H$, using $cH = H \iff c \in H$.

$ab^{-1} \in H$ is the test for **right** cosets, $Ha = Hb$. In $S_3$ with $H = \{e, (1\,2)\}$, $a = (1\,3)$, $b = (1\,3)(1\,2)$ we have $aH = bH$ but $ab^{-1} \notin H$.
"$a, b \in H$" is sufficient but not necessary: $aH = aH$ for every $a$.""")

T.single(1, ["intersection-union", "subgroups-z-zn"],
    r"In $(\Z, +)$, the subgroup $4\Z \cap 6\Z$ equals",
    [r"$12\Z$", r"$2\Z$", r"$24\Z$", r"$10\Z$"],
    r"""An integer lies in both iff it is a common multiple of 4 and 6, that is, a multiple of
$$\operatorname{lcm}(4, 6) = 12.$$
So $4\Z \cap 6\Z = 12\Z$. $2\Z = \gcd$ gives the **sum** $4\Z + 6\Z$; $24\Z$ uses the product $4\cdot 6$ instead of the lcm.""")

T.single(1, ["lagrange"],
    r"Every group of order $7$ is",
    [r"cyclic",
     r"abelian but not necessarily cyclic",
     r"possibly non-abelian",
     r"abelian, with exactly three subgroups"],
    r"""Take $a \ne e$. By Lagrange $o(a) \mid 7$ and $o(a) \ne 1$, so $o(a) = 7$ and
$$\langle a\rangle = G.$$
So $G$ is cyclic (hence abelian), and its only subgroups are $\{e\}$ and $G$. "Abelian but not necessarily cyclic" undersells the result: prime order forces cyclic.""")

# ---------------------------------------------------------------- medium singles
T.single(2, ["subgroup-tests", "subgroups-z-zn"],
    r"Which of the following subsets of $\Z_{12}$ is a subgroup?",
    [r"$\{0, 3, 6, 9\}$", r"$\{0, 3, 6\}$", r"$\{0, 4, 6, 8\}$", r"$\{0, 1, 11\}$"],
    r"""For a finite nonempty subset, closure is enough. $\{0, 3, 6, 9\} = \langle 3\rangle$ is closed under addition mod 12 (e.g. $6 + 9 = 15 \equiv 3$).

- $\{0, 3, 6\}$: $3 + 6 = 9 \notin$ the set.
- $\{0, 4, 6, 8\}$: $4 + 6 = 10 \notin$ the set; also its order 4 would force it to be $\langle 3\rangle$.
- $\{0, 1, 11\}$: $1 + 1 = 2 \notin$ the set.""")

T.single(2, ["intersection-union", "lagrange"],
    r"In $S_3$, let $H = \{e, (1\,2)\}$ and $K = \{e, (1\,3)\}$. Then",
    [r"$\lvert HK\rvert = 4$, so $HK$ is not a subgroup",
     r"$\lvert HK\rvert = 4$, and $HK$ is a subgroup",
     r"$HK = S_3$",
     r"$\lvert HK\rvert = 2$"],
    r"""$H \cap K = \{e\}$, so
$$\lvert HK\rvert = \frac{\lvert H\rvert\,\lvert K\rvert}{\lvert H\cap K\rvert} = \frac{2\cdot 2}{1} = 4.$$
The formula counts $HK$ whether or not it is a subgroup. Since $4 \nmid 6$, Lagrange says $HK$ cannot be a subgroup of $S_3$ (equivalently $HK \ne KH$).""")

T.single(2, ["cosets", "lagrange"],
    r"$G$ is a finite group with subgroups $H \le K \le G$. If $\lvert G\rvert = 60$, $[G : K] = 3$ and $[K : H] = 4$, then $\lvert H\rvert$ equals",
    [r"$5$", r"$12$", r"$20$", r"$15$"],
    r"""By the tower law,
$$[G : H] = [G : K]\,[K : H] = 3\cdot 4 = 12, \qquad \lvert H\rvert = \frac{60}{12} = 5.$$
$20 = 60/3$ is $\lvert K\rvert$; $15 = 60/4$ uses only one index.""")

T.single(2, ["subgroups-z-zn"],
    r"The subgroup of $\Z_{24}$ of order $6$ is",
    [r"$\langle 4\rangle$", r"$\langle 6\rangle$", r"$\langle 3\rangle$", r"$\langle 2\rangle$"],
    r"""In $\Z_n$, $\lvert\langle a\rangle\rvert = n/\gcd(a, n)$. The unique subgroup of order $d$ is $\langle n/d\rangle$:
$$\langle 24/6\rangle = \langle 4\rangle = \{0, 4, 8, 12, 16, 20\}.$$
$\langle 6\rangle$ has order $4$, $\langle 3\rangle$ order $8$, $\langle 2\rangle$ order $12$. Picking $\langle 6\rangle$ confuses the generator with the order.""")

T.single(2, ["lagrange"],
    r"The last digit of $7^{222}$ is",
    [r"$9$", r"$1$", r"$7$", r"$3$"],
    r"""Work mod 10. $\gcd(7, 10) = 1$ and $\varphi(10) = 4$, so Euler gives $7^4 \equiv 1 \pmod{10}$. Since $222 = 4\cdot 55 + 2$,
$$7^{222} \equiv 7^2 = 49 \equiv 9 \pmod{10}.$$
$3$ is $7^3 \bmod 10$ (exponent reduced mod 4 off by one); $1$ assumes $4 \mid 222$.""")

T.single(2, ["centre-normaliser", "lagrange"],
    r"In the quaternion group $Q_8 = \{\pm1, \pm i, \pm j, \pm k\}$, the order of the centraliser $C(i)$ is",
    [r"$4$", r"$2$", r"$8$", r"$6$"],
    r"""$\pm1$ commute with everything, and $\pm i$ commute with $i$. But $ij = k$ while $ji = -k$, and similarly for $k$, so $\pm j, \pm k \notin C(i)$:
$$C(i) = \{1, -1, i, -i\} = \langle i\rangle.$$
$2$ is $\lvert Z(Q_8)\rvert$; $6$ is impossible since $6 \nmid 8$.""")

T.single(2, ["subgroups-z-zn"],
    r"The number of subgroups of $(\Z, +)$ that contain $6\Z$ is",
    [r"$4$", r"$2$", r"$3$", r"infinitely many"],
    r"""Every subgroup is $n\Z$ with $n \ge 0$, and $6\Z \subseteq n\Z \iff n \mid 6$. The divisors of 6 are $1, 2, 3, 6$, giving
$$\Z,\ 2\Z,\ 3\Z,\ 6\Z.$$
So there are $4$. Counting only the proper ones $2\Z, 3\Z, 6\Z$ gives the tempting $3$.""")

T.single(2, ["subgroups-z-zn"],
    r"The number of subgroups of $\Z_{60}$ is",
    [r"$12$", r"$16$", r"$60$", r"$6$"],
    r"""$\Z_n$ has exactly one subgroup for each positive divisor of $n$, so the count is $\tau(n)$:
$$60 = 2^2\cdot 3\cdot 5, \qquad \tau(60) = (2+1)(1+1)(1+1) = 12.$$
$16 = \varphi(60)$ counts the generators of $\Z_{60}$, not its subgroups.""")

# ---------------------------------------------------------------- hard singles
T.single(3, ["subgroups-z-zn", "intersection-union"],
    r"In $\Z_{36}$, let $H$ be the subgroup of order $12$ and $K$ the subgroup of order $18$. The order of $H + K$ is",
    [r"$36$", r"$216$", r"$6$", r"$30$"],
    r"""In a cyclic group, $H \cap K$ is the subgroup of order $\gcd(12, 18) = 6$. Then
$$\lvert H + K\rvert = \frac{\lvert H\rvert\,\lvert K\rvert}{\lvert H\cap K\rvert} = \frac{12\cdot 18}{6} = 36,$$
so $H + K = \Z_{36}$. $216 = 12\cdot 18$ forgets the intersection; $6$ is $\lvert H\cap K\rvert$.""")

T.single(3, ["intersection-union", "lagrange"],
    r"$H$ and $K$ are two distinct subgroups of order $5$ in a finite group $G$. Then the number of elements in $HK = \{hk : h \in H, k \in K\}$ is",
    [r"$25$", r"$5$", r"$10$", r"$9$"],
    r"""$H \cap K$ is a subgroup of $H$, so its order divides 5; it is not $5$ since $H \ne K$. So $H \cap K = \{e\}$ and
$$\lvert HK\rvert = \frac{5\cdot 5}{1} = 25.$$
$HK$ need not be a subgroup (in $A_5$, $25 \nmid 60$), but the count holds anyway. $9 = 4 + 4 + 1$ is $\lvert H\cup K\rvert$, not $\lvert HK\rvert$.""")

T.single(3, ["intersection-union"],
    r"The least number of proper subgroups whose union is the Klein four-group $V_4$ is",
    [r"$3$", r"$2$", r"$4$", r"$V_4$ is not a union of proper subgroups"],
    r"""No group is the union of two proper subgroups: if $G = H\cup K$, the union is a subgroup, so $H \subseteq K$ or $K \subseteq H$, and then $G$ equals one of them.

But the three subgroups of order 2 cover $V_4 = \{e, a, b, c\}$:
$$V_4 = \{e, a\}\cup\{e, b\}\cup\{e, c\}.$$
So the least number is $3$.""")

T.single(3, ["cosets"],
    r"In $S_3$, let $H = \{e, (1\,2)\}$. How many left cosets of $H$ are also right cosets of $H$?",
    [r"$1$", r"$3$", r"$2$", r"$0$"],
    r"""With right-to-left composition, the left cosets are
$$H,\quad (1\,3)H = \{(1\,3), (1\,2\,3)\},\quad (2\,3)H = \{(2\,3), (1\,3\,2)\},$$
and the right cosets are $H$, $H(1\,3) = \{(1\,3), (1\,3\,2)\}$, $H(2\,3) = \{(2\,3), (1\,2\,3)\}$.

Only $H$ appears in both lists, so the answer is $1$. (With the other composition convention the two lists swap, and the count is the same.) $3$ would hold for a subgroup of index 2 such as $A_3$.""")

# ---------------------------------------------------------------- statements
T.statements(2, ["subgroup-tests"],
    r"Let $G$ be a group and $H$ a nonempty subset of $G$. Consider the statements:",
    [r"If $H$ is finite and $ab \in H$ for all $a, b \in H$, then $H$ is a subgroup.",
     r"If $ab^{-1} \in H$ for all $a, b \in H$, then $H$ is a subgroup.",
     r"If $ab \in H$ for all $a, b \in H$, then $H$ is a subgroup."],
    [r"1 and 2 only", r"1, 2 and 3", r"2 only", r"2 and 3 only"],
    r"""1. True: the finite test. Powers of $a$ repeat, so $a^{-1}$ is a power of $a$ and lies in $H$.
2. True: the one-step test.
3. False for infinite $H$: $\N = \{1, 2, 3, \dots\}$ is closed under $+$ in $(\Z, +)$ but is not a subgroup.

So the answer is 1 and 2 only.""")

T.statements(3, ["subgroup-tests", "intersection-union", "centre-normaliser"],
    r"Consider the statements:",
    [r"In an abelian group, the elements of finite order form a subgroup.",
     r"In $GL_2(\Q)$, the elements of finite order form a subgroup.",
     r"The intersection of any family of subgroups of a group is a subgroup."],
    [r"1 and 3 only", r"1, 2 and 3", r"3 only", r"2 and 3 only"],
    r"""1. True. If $a^m = e$ and $b^n = e$ in an abelian group, then $(ab^{-1})^{mn} = (a^m)^n (b^n)^{-m} = e$.
2. False. $A = \begin{pmatrix}0 & -1\\ 1 & 0\end{pmatrix}$ has order 4 and $B = \begin{pmatrix}0 & 1\\ -1 & -1\end{pmatrix}$ has order 3, but
$$AB = \begin{pmatrix}1 & 1\\ 0 & 1\end{pmatrix}, \qquad (AB)^n = \begin{pmatrix}1 & n\\ 0 & 1\end{pmatrix} \ne I \text{ for } n \ge 1,$$
so $AB$ has infinite order. Commutativity was essential in 1.
3. True: $e$ is in every member, and if $a, b$ lie in all of them so does $ab^{-1}$.""")

T.statements(2, ["lagrange"],
    r"Let $G$ be a finite group. Consider the statements:",
    [r"If $d$ divides $\lvert G\rvert$, then $G$ has a subgroup of order $d$.",
     r"The order of every element of $G$ divides $\lvert G\rvert$.",
     r"If $\lvert G\rvert$ is prime, then $G$ has exactly two subgroups."],
    [r"2 and 3 only", r"1, 2 and 3", r"1 and 2 only", r"2 only"],
    r"""1. False: the converse of Lagrange fails. $A_4$ has order 12 but no subgroup of order 6.
2. True: $o(a) = \lvert\langle a\rangle\rvert$ divides $\lvert G\rvert$ by Lagrange.
3. True: the subgroup orders divide $p$, so they are $1$ and $p$, giving exactly $\{e\}$ and $G$ (and $\{e\} \ne G$ since $p \ge 2$).""")

# ---------------------------------------------------------------- match
T.match(3, ["subgroups", "subgroups-z-zn", "lagrange"],
    r"Match each group with its total number of subgroups (including the trivial subgroup and the group itself).",
    [r"$\Z_{12}$", r"Klein four-group $V_4$", r"$\Z_7$", r"$A_4$"],
    [r"$2$", r"$5$", r"$6$", r"$10$"],
    [r"A-3, B-2, C-1, D-4", r"A-2, B-3, C-1, D-4", r"A-3, B-2, C-4, D-1", r"A-4, B-2, C-1, D-3"],
    r"""- $\Z_{12}$: one subgroup per divisor of 12, so $\tau(12) = 6$ (A-3).
- $V_4$: $\{e\}$, three of order 2, and $V_4$: $5$ (B-2).
- $\Z_7$: prime order, only $\{e\}$ and $\Z_7$: $2$ (C-1).
- $A_4$: $1 + 3 + 4 + 1 + 1 = 10$ (trivial, order 2, order 3, the $V_4$ of order 4, $A_4$); no subgroup of order 6 (D-4).""")

T.match(2, ["centre-normaliser"],
    r"Match each group with its centre.",
    [r"$S_3$", r"$Q_8$", r"$GL_2(\R)$", r"an abelian group $G$"],
    [r"$G$ itself", r"$\{1, -1\}$", r"$\{e\}$", r"$\{\lambda I : \lambda \in \R,\ \lambda \ne 0\}$"],
    [r"A-3, B-2, C-4, D-1", r"A-2, B-3, C-4, D-1", r"A-3, B-2, C-1, D-4", r"A-1, B-2, C-4, D-3"],
    r"""- $Z(S_3) = \{e\}$: each transposition fails to commute with the other two (A-3).
- $Z(Q_8) = \{\pm1\}$: $i, j, k$ pairwise anticommute (B-2).
- $Z(GL_2(\R))$: commuting with $I + E_{12}$ and $I + E_{21}$ forces a scalar matrix $\lambda I$, $\lambda \ne 0$ (C-4).
- $Z(G) = G$ exactly when $G$ is abelian (D-1).""")

# ---------------------------------------------------------------- assertion-reason
T.assertion_reason(2, ["lagrange"],
    r"A group of prime order $p$ has no subgroups other than $\{e\}$ and itself.",
    r"The order of a subgroup of a finite group divides the order of the group.",
    0,
    r"""Both are true. R is Lagrange's theorem. Applied to $\lvert G\rvert = p$, the only possible subgroup orders are $1$ and $p$, which gives A directly. So R explains A.""")

T.assertion_reason(3, ["lagrange"],
    r"The alternating group $A_4$ has a subgroup of order $6$.",
    r"$\lvert A_4\rvert = 12$, and $6$ divides $12$.",
    3,
    r"""R is true: $\lvert A_4\rvert = 4!/2 = 12$. A is false. A subgroup of order 6 has index 2, so it contains the square of every element. Each 3-cycle $\sigma$ equals $(\sigma^2)^2$, so the subgroup would contain all eight 3-cycles and $e$: at least 9 elements. The converse of Lagrange fails.""")

T.assertion_reason(2, ["intersection-union"],
    r"$2\Z \cup 3\Z$ is not a subgroup of $(\Z, +)$.",
    r"The union of two subgroups of a group is never a subgroup.",
    2,
    r"""A is true: $2, 3 \in 2\Z\cup 3\Z$ but $2 + 3 = 5$ is in neither. R is false: $H \cup K$ is a subgroup exactly when one contains the other, e.g. $4\Z\cup 8\Z = 4\Z$.""")

T.assertion_reason(2, ["lagrange"],
    r"$a^8 \equiv 1 \pmod{15}$ for every integer $a$ with $\gcd(a, 15) = 1$.",
    r"Every group of prime order is cyclic.",
    1,
    r"""A is true: $U(15)$ has order $\varphi(15) = 8$, so $a^8 = 1$ in $U(15)$ by Lagrange (Euler's theorem). R is also true, but $8$ is not prime and R plays no part in A. So both are true and R does not explain A.""")

T.assertion_reason(3, ["intersection-union", "lagrange"],
    r"In $S_3$, with $H = \{e, (1\,2)\}$ and $K = \{e, (1\,3)\}$, the set $HK$ is not a subgroup.",
    r"$\lvert HK\rvert = \lvert H\rvert\lvert K\rvert/\lvert H\cap K\rvert = 4$, which does not divide $\lvert S_3\rvert = 6$.",
    0,
    r"""R is true: $H \cap K = \{e\}$, so $\lvert HK\rvert = 4$, and $4 \nmid 6$. By Lagrange no subset of size 4 can be a subgroup of $S_3$, so A follows from R. Both true, and R explains A.""")


# ======================================================================== checks
def check():
    import itertools
    import sympy as sp
    from sympy.combinatorics import Permutation, PermutationGroup
    from sympy.combinatorics.named_groups import SymmetricGroup, AlternatingGroup
    from sympy import totient, divisor_count

    # ---- generic brute-force helpers
    def is_subgroup(S, mul, inv, e):
        S = set(S)
        return bool(S) and e in S and all(mul(a, inv(b)) in S for a in S for b in S)

    def all_subgroups(G, mul, inv, e):
        """All subgroups, built as closures of subsets of generators (small groups only)."""
        G = list(G)
        def closure(gens):
            H = {e} | set(gens)
            while True:
                new = {mul(a, b) for a in H for b in H} | {inv(a) for a in H}
                if new <= H:
                    return frozenset(H)
                H |= new
        subs = set()
        for r in range(0, 3):          # every subgroup of these small groups is 2-generated
            for gens in itertools.combinations(G, r):
                subs.add(closure(gens))
        return subs

    def zn(n):
        return list(range(n)), (lambda a, b: (a + b) % n), (lambda a: (-a) % n), 0

    # sympy: p*q applies p first. Right-to-left product "pq" (apply q first) = q*p.
    def rl(p, q):
        return q * p
    def cyc(*c):
        return Permutation([[x - 1 for x in c]], size=3)
    e3 = Permutation([0, 1, 2])
    S3 = list(SymmetricGroup(3).elements)
    s_mul = rl
    s_inv = lambda a: a ** -1

    # q1: 5Z one-step test on a window; N fails (no 0); odds miss 0; {0,1,-1} not closed
    assert all((5*k - 5*l) % 5 == 0 for k in range(-20, 20) for l in range(-20, 20))
    assert 0 not in range(1, 100) and 1 - 2 not in range(1, 100)
    assert 1 + 1 not in {0, 1, -1}

    # q2: cosets of 6Z in Z: residues mod 6
    eq(len({k % 6 for k in range(-100, 100)}), 6, "q2")

    # q3: element orders in group of order 15 are divisors of 15
    assert 6 not in sp.divisors(15) and {3, 5, 15} <= set(sp.divisors(15))
    eq(15 // sp.gcd(1, 15), 15, "q3 Z15 has an element of order 15")

    # q4
    eq(pow(3, 100, 7), 4, "q4")

    # q5: cosets of <4> in Z12
    cos = {frozenset((a + h) % 12 for h in (0, 4, 8)) for a in range(12)}
    eq(len(cos), 4, "q5")

    # q6: aH = bH iff a^-1 b in H; ab^-1 fails in S3
    H = {e3, cyc(1, 2)}
    def lc(a, H): return frozenset(rl(a, h) for h in H)
    def rc(H, a): return frozenset(rl(h, a) for h in H)
    for a in S3:
        for b in S3:
            assert (lc(a, H) == lc(b, H)) == (rl(s_inv(a), b) in H)
    a = cyc(1, 3); b = rl(cyc(1, 3), cyc(1, 2))
    assert lc(a, H) == lc(b, H) and rl(a, s_inv(b)) not in H
    c3 = cyc(1, 2, 3)
    assert rl(c3, c3) not in H              # cH = cH but c*c not in H: rules out 'ab in H'
    assert a not in H                            # aH = aH with a not in H

    # q7: 4Z ∩ 6Z = 12Z
    R = range(-200, 201)
    eq(sp.ilcm(4, 6), 12, "q7")
    assert {x for x in R if x % 4 == 0 and x % 6 == 0} == {x for x in R if x % 12 == 0}

    # q8: groups of prime order cyclic: every nonidentity element of Z7 generates
    assert all(len({(k * a) % 7 for k in range(7)}) == 7 for a in range(1, 7))

    # q9: subsets of Z12
    G, m, i, e = zn(12)
    assert is_subgroup({0, 3, 6, 9}, m, i, e), "q9a"
    for S in ({0, 3, 6}, {0, 4, 6, 8}, {0, 1, 11}):
        assert not is_subgroup(S, m, i, e), "q9 distractor"

    # q10 / AR q30: |HK| in S3 = 4
    K = {e3, cyc(1, 3)}
    HK = {rl(h, k) for h in H for k in K}
    eq(len(HK), 4, "q10")
    assert not is_subgroup(HK, s_mul, s_inv, e3), "q10 not subgroup"
    assert 6 % 4 != 0, "q30 4 does not divide 6"
    A3 = {e3, cyc(1, 2, 3), cyc(1, 3, 2)}
    eq(len({rl(h, k) for h in H for k in A3}), 6, "HA3 = S3")

    # q11: tower law
    eq(sp.Rational(60, 3 * 4), 5, "q11")

    # q12: subgroup of Z24 of order 6
    def gen(a, n): return {(k * a) % n for k in range(n)}
    eq(len(gen(4, 24)), 6, "q12"); eq(len(gen(6, 24)), 4, ""); eq(len(gen(3, 24)), 8, ""); eq(len(gen(2, 24)), 12, "")

    # q13: last digit of 7^222
    eq(pow(7, 222, 10), 9, "q13"); eq(totient(10), 4, "phi10")

    # q14: C(i) in Q8 (as 2x2 complex matrices)
    I2 = sp.eye(2); qi = sp.Matrix([[sp.I, 0], [0, -sp.I]]); qj = sp.Matrix([[0, 1], [-1, 0]]); qk = qi * qj
    assert qi**2 == -I2 and qj**2 == -I2 and qk**2 == -I2 and qi*qj*qk == -I2
    Q8 = [I2, -I2, qi, -qi, qj, -qj, qk, -qk]
    eq(len([g for g in Q8 if g * qi == qi * g]), 4, "q14")
    eq(len([g for g in Q8 if all(g * h == h * g for h in Q8)]), 2, "Z(Q8)")

    # q15: subgroups of Z containing 6Z: n | 6
    eq(len(sp.divisors(6)), 4, "q15")

    # q16: subgroups of Z60
    G, m, i, e = zn(60)
    eq(len({frozenset(gen(a, 60)) for a in range(60)}), 12, "q16"); eq(divisor_count(60), 12, "")
    eq(totient(60), 16, "q16 distractor")

    # q18: Z36, |H|=12, |K|=18
    H36 = gen(3, 36); K36 = gen(2, 36)
    assert len(H36) == 12 and len(K36) == 18
    eq(len(H36 & K36), 6, "q18 cap"); eq(len({(h + k) % 36 for h in H36 for k in K36}), 36, "q18")

    # q19: two distinct order-5 subgroups in A5: |HK| = 25
    A5 = AlternatingGroup(5)
    fives = [g for g in A5.elements if g.order() == 5]
    H5 = set(PermutationGroup([fives[0]]).elements)
    K5 = next(set(PermutationGroup([f]).elements) for f in fives if f not in H5)
    eq(len(H5 & K5), 1, "q19 cap")
    eq(len({h * k for h in H5 for k in K5}), 25, "q19")
    eq(len(H5 | K5), 9, "q19 distractor union")

    # q20: V4 = Z2 x Z2
    V = [(a, b) for a in range(2) for b in range(2)]
    vm = lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)
    vi = lambda x: x
    vsubs = all_subgroups(V, vm, vi, (0, 0))
    eq(len(vsubs), 5, "V4 subgroup count")
    proper = [s for s in vsubs if len(s) < 4]
    assert not any(set(a) | set(b) == set(V) for a in proper for b in proper)
    assert any(set(a) | set(b) | set(c) == set(V) for a, b, c in itertools.combinations(proper, 3))

    # q21: left cosets that are also right cosets
    L = {lc(a, H) for a in S3}; Rr = {rc(H, a) for a in S3}
    eq(len(L & Rr), 1, "q21")
    assert lc(cyc(1, 3), H) == frozenset({cyc(1, 3), cyc(1, 2, 3)}), "notes (13)H"
    assert rc(H, cyc(1, 3)) == frozenset({cyc(1, 3), cyc(1, 3, 2)}), "notes H(13)"
    assert lc(cyc(2, 3), H) == frozenset({cyc(2, 3), cyc(1, 3, 2)}), "notes (23)H"
    assert rc(H, cyc(2, 3)) == frozenset({cyc(2, 3), cyc(1, 2, 3)}), "notes H(23)"
    eq(len({lc(a, A3) for a in S3} & {rc(A3, a) for a in S3}), 2, "A3 index 2: all cosets agree")

    # q22: statement 3 counterexample N in Z: closed but 1 has no inverse in N
    assert all(a + b >= 1 for a in range(1, 30) for b in range(1, 30)) and 0 not in range(1, 30)
    # finite test on all nonempty subsets of Z6 and S3: closure <=> subgroup
    G6, m6, i6, e6 = zn(6)
    for r in range(1, 7):
        for S in itertools.combinations(G6, r):
            closed = all(m6(a, b) in S for a in S for b in S)
            assert closed == is_subgroup(S, m6, i6, e6)
    for r in range(1, 7):
        for S in itertools.combinations(S3, r):
            closed = all(s_mul(a, b) in S for a in S for b in S)
            assert closed == is_subgroup(S, s_mul, s_inv, e3)

    # q23: torsion in GL2(Q)
    A = sp.Matrix([[0, -1], [1, 0]]); B = sp.Matrix([[0, 1], [-1, -1]])
    assert A**4 == I2 and A**2 != I2 and B**3 == I2 and B != I2
    n = sp.symbols("n", positive=True, integer=True)
    assert A * B == sp.Matrix([[1, 1], [0, 1]])
    assert all((A * B)**k != I2 for k in range(1, 50))
    # torsion subgroup of abelian Z12 x Z ... finite check: elements of finite order in Z_4 x Z_6 closed
    # intersection of subgroups of Z24 is a subgroup
    subs24 = {frozenset(gen(a, 24)) for a in range(24)}
    G24, m24, i24, e24 = zn(24)
    assert all(is_subgroup(a & b, m24, i24, e24) for a in subs24 for b in subs24)

    # q24 / AR q27: A4 has no subgroup of order 6; subgroup count 10
    A4 = AlternatingGroup(4)
    A4el = list(A4.elements)
    a4subs = all_subgroups(A4el, lambda x, y: x * y, lambda x: x ** -1, A4.identity)
    eq(len(a4subs), 10, "A4 subgroups")
    assert sorted(len(s) for s in a4subs) == [1, 2, 2, 2, 3, 3, 3, 3, 4, 12], "A4 subgroup orders"
    assert not any(len(s) == 6 for s in a4subs)
    # brute force over all 6-subsets containing e as well
    others = [g for g in A4el if g != A4.identity]
    cnt = 0
    for S in itertools.combinations(others, 5):
        T6 = set(S) | {A4.identity}
        if all(x * y in T6 for x in T6 for y in T6):
            cnt += 1
    eq(cnt, 0, "A4 no order-6 subgroup (all 6-subsets)")
    eq(len([g for g in A4el if g.order() == 3]), 8, "eight 3-cycles")
    assert all((g**2)**2 == g for g in A4el if g.order() == 3)
    # q24 statement 3: prime order -> exactly two subgroups
    G7, m7, i7, e7 = zn(7)
    eq(len(all_subgroups(G7, m7, i7, e7)), 2, "Z7 subgroups")

    # q25 match: Z12 -> 6, V4 -> 5, Z7 -> 2, A4 -> 10
    G12, m12, i12, e12 = zn(12)
    eq(len(all_subgroups(G12, m12, i12, e12)), 6, "Z12 subgroups")
    # notes: S3 and Q8 have 6 subgroups each
    eq(len(all_subgroups(S3, s_mul, s_inv, e3)), 6, "S3 subgroups")
    Qkeys = [tuple(g) for g in Q8]
    qd = {tuple(g): g for g in Q8}
    qm = lambda x, y: tuple(qd[x] * qd[y]); qinv = lambda x: tuple(qd[x].inv())
    eq(len(all_subgroups(Qkeys, qm, qinv, tuple(I2))), 6, "Q8 subgroups")

    # q26 match: centres
    eq(len([z for z in S3 if all(rl(z, g) == rl(g, z) for g in S3)]), 1, "Z(S3)")
    a_, b_, c_, d_ = sp.symbols("a b c d")
    X = sp.Matrix([[a_, b_], [c_, d_]])
    E12 = sp.Matrix([[1, 1], [0, 1]]); E21 = sp.Matrix([[1, 0], [1, 1]])
    sol = sp.solve(list(X * E12 - E12 * X) + list(X * E21 - E21 * X), [b_, c_, d_], dict=True)
    eq(sol[0][b_], 0, "GL centre b"); eq(sol[0][c_], 0, "GL centre c"); eq(sol[0][d_], a_, "GL centre d")

    # AR q28: 2 + 3 = 5 not in 2Z ∪ 3Z; 4Z ∪ 8Z = 4Z
    assert 5 % 2 and 5 % 3
    assert {x for x in R if x % 4 == 0 or x % 8 == 0} == {x for x in R if x % 4 == 0}

    # AR q29: a^8 = 1 mod 15 for gcd(a,15)=1
    eq(totient(15), 8, "phi15")
    assert all(pow(a, 8, 15) == 1 for a in range(1, 15) if sp.gcd(a, 15) == 1)

    # notes: 3^100 mod 7 and examples
    eq(pow(3, 4, 7), 4, "notes 81 mod 7")
    eq(sp.igcd(4, 6), 2, "4Z+6Z = 2Z")
    assert sorted(len(s) for s in all_subgroups(G12, m12, i12, e12)) == [1, 2, 3, 4, 6, 12], "Z12 orders"
    eq(divisor_count(24), 8, "tau 24")


T.write(check)
