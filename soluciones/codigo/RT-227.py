import sys
from fractions import Fraction

from comun_10 import portico

_, v, _ = portico()


t = v.groupby("formato").agg(validas=("folio", "size"), cobro=("cobro", "sum"))
(n0, c0), (n1, c1) = t.itertuples(index=False, name=None)
p0, p1 = Fraction(c0, n0), Fraction(c1, n1)
for a, b in [((n1 - n0) * p0, n1 * (p1 - p0)), ((n1 - n0) * p1, n0 * (p1 - p0))]:
    assert a + b == c1 - c0
    print(
        "Volumen y ticket en soles",
        round(float(a / 100), 2),
        round(float(b / 100), 2),
        file=sys.stderr,
    )
t["media"] = [round(p0), round(p1)]
print(t.to_csv(), end="")
