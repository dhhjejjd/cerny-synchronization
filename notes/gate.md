# A prime cycle with one exceptional input

Let a complete synchronizing automaton have n >= 2p states. A letter
a cycles a set Y of prime size p. Its action elsewhere is arbitrary.
Suppose a letter b has exactly one input g with gb outside Y. Write
x=gb. There are no conditions on the multiplicities inside Y.

**Theorem.** The reset threshold is at most (n-1)^2 in either case.

1. The alphabet is binary, consisting of a and b.
2. The alphabet is arbitrary, g belongs to Y and n >= 2p+2.

The second assertion also allows several inputs outside Y to map
to x, provided Qb is contained in Y union {x} and g is the unique
input in Y sent to x, **if** x and all its a-iterates outside Y
are sent into Y by b.

In particular the binary result covers two equal prime cycles with
arbitrary traffic through b subject to just one input landing in
the first cycle. It needs no average hypothesis. For two such cycles
the one-letter expected balance in [raw averaging](rawlaw.md) is
impossible with positive weight on b, since the first cycle receives
one unit instead of p. This concerns that choice of core and return.

## Cost of entering Y

Write m=n-p. We use the [one-class case](basin.md) of the prime
cycle argument, following [Steinberg](https://arxiv.org/abs/1005.1835).
If Qv is contained in Y and H=|v|, the bound is

    H + (p-1)(n+H-1) = pH + (p-1)(n-1).                   (1)

Indeed if v permutes Y, the pushforward by v modulo constants on Y
has rank p-1. Starting with unit masses on Y, the span of reachable
columns up to each length grows strictly until this test detects a
word u, since a reset is detected. Thus |u|<=m+1 and uv is singular
on Y. If v is singular already take u empty.

More generally given any singular self-map w on Y and prefix v,
we can charge

    H + (p-1)|w| + (p-2)(p-1).                             (2)

The nonzero indegree deviation of w spans the zero-sum space under
rotation by irreducibility of the prime cyclotomic polynomial.
Thus any proper nonempty target expands under inverse image by w
followed in forward order by at most p-1 rotations, since the gains
sum to zero and are not all zero. Choose the first singleton at a
collision, needing no rotation. This proves (2) and hence (1).

Formula (1) suffices when pH <= m(n-1). For m=p this permits
H<=2p-1. For m>=p+1 it permits H<=n+1, since the slack at n+1
is (m-p-1)(m+p). For m>=p+2 it permits H<=n+2 as well.

## Binary alphabet

For n=4 and n=6 at n=2p the finite check below gives maximum
thresholds 7 and 17 respectively. In all other cases start with b.

If g is outside Y and x differs from g, bb suffices as prefix.
If x=g, synchronization forces xa different from g, since otherwise
g is fixed and Y invariant. Then bab suffices. Now assume g in Y.
If the a-orbit of x enters Y, it does so within m steps, giving
H<=m+1. Hence assume the orbit stays outside.

Whenever the current image lies in Y union {x} and omits z in Y,
rotate z to g and apply b. This costs at most p and lands in Y.
Thus if Qb misses a point of Y we are done. If |Yb|<p, then
Qbb is contained in Yb union {xb}, of size at most p, and contains
x because Qb contains Y. The same procedure gives H<=p+2,
sufficient for p>=3 or m>=p+1.

It remains that Qb=Y union {x} and Yb=(Y minus {y}) union {x}.
Write x_i=x a^i. There must be an i with x_i b different from y.
Otherwise after the first b the image always consists of all Y and
one point of the orbit of x, contradicting synchronization. Choose
the least i, so i<=m-1. Let j in [0,p-1] rotate y to g. Then

    v = b a^i b a^j b

lands in Y since Q b a^i b = Yb. Its length is at most n+1.
Only m=p>=5 needs further work.

* If i=j, the shorter word w=b a^j b maps Y into Y and misses y,
  as x_j b differs from y. Formula (2) costs at most
  2p+1 + (p-1)(p+2) + (p-2)(p-1) = 2p^2+1, within the square.
* For i different from j, H<=2p. Only H=2p needs a saving.
  Here {i,j}={p-2,p-1}. If v is singular on Y, (2) suffices.
  Otherwise one of bv and bav must be singular on Y. Indeed if
  both permute Y, the missing point y a^t after b a^t forces
  x_t v = (y a^t)v for t=0,1. The two right sides are distinct.
  But i>=p-2>=3, so x_0 b=x_1 b=y by minimality and v starts
  with b. This contradiction gives |w|<=H+2. Formula (2) costs
  at most 2p + (p-1)3p, within the square for p>=5.

## Arbitrary alphabet with two extra outsiders

Assume g in Y and m>=p+2. If x enters Y use the short prefix as
above. Otherwise the rotated gap procedure still works, including
under the stated relaxation. We may assume Qb=D=Y union {x}.
Apply the dimension test from (1) to masses on D with final map b
onto D. This test has rank p. A reset is detected, so some u of
length at most n-p makes D u b a proper subset of D. Thus after
b u b either we are in Y or a point of Y is missing. Rotate the
gap and apply b in the latter case. Total cost is at most
2+n-p+p=n+2. This proves the second assertion.

## Checks and limits

Run [check-gate.py](check-gate.py) with Python 3.10+ and assertions
enabled. For n=2p with p=2,3 label the cycle in cyclic order.
If g is internal, rotation and outsider relabeling give g=0,x=p.
Otherwise label g=p and x=p or p+1. All functions on outsiders for
a and all remaining values of b in Y are enumerated. Breadth-first
search on images gives exact reset distances. The 384 and 157464
normalized inputs include 200 and 122736 synchronizing instances
respectively, with maxima 7 and 17. The small binary cases use this
finite computation as part of the proof. The checker also tests
prefixes of length 2p for p=5,7,11,17. No formalization is claimed.
The argument leaves general multiple exceptional inputs and the
unrestricted conjecture open.
