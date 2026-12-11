#!/usr/bin/env python3
"""Exact independent check of Buss-Williams Lemmas 7.13, 7.23, 7.12.

Source: https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
Theorem 9.18 characterizes the paper's ABE inference system, not all lower
bound methods. This program certifies a finite derivation at c=623/500,
epsilon=623/1000 using rational arithmetic only. It is not a proof of P != NP.
"""

from __future__ import annotations

import ast
import json
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

C = F(623, 500)
EPS = F(623, 1000)


@dataclass(frozen=True)
class Triple:
    mu: F
    nu: F
    ell: int
    tree: str
    leaves: int

    def rho(self) -> F:
        return C * (C + self.ell * EPS) * self.nu / (C + EPS)


def encode(q: F) -> dict[str, object]:
    return {"numerator": str(q.numerator), "denominator": str(q.denominator),
            "decimal": float(q)}


def combine(left: Triple, right: Triple) -> Triple:
    """The max composition of Lemma 7.23, equations 7.24--7.26."""
    rho_left = left.rho()
    mu = max(left.mu, rho_left * right.mu)
    # Reconstruct the ABE implementation of the max operation: use E to
    # increase only the right mu, then B with its explicit side condition.
    weakened_right_mu = max(right.mu, left.mu / rho_left)
    assert weakened_right_mu >= right.mu
    assert left.mu <= rho_left * weakened_right_mu
    assert mu == rho_left * weakened_right_mu
    nu_reciprocal = F(1) / ((C + EPS) * left.mu) + F(1) / (rho_left * right.nu)
    nu = F(1) / nu_reciprocal
    # Check independently against the paper's displayed unrearranged 7.25.
    nu_displayed = (
        C * (C + EPS) * (C + left.ell * EPS) * left.mu * left.nu * right.nu
        / ((C + EPS) ** 2 * left.mu
           + C * (C + left.ell * EPS) * left.nu * right.nu)
    )
    assert nu == nu_displayed
    out = Triple(mu, nu, right.ell + 1,
                 f"({left.tree},{right.tree})", left.leaves + right.leaves)
    assert out.mu >= 1 and 0 < out.nu < 1 and out.ell >= 1
    return out


def record(name: str, triple: Triple) -> dict[str, object]:
    return {"name": name, "mu": encode(triple.mu), "nu": encode(triple.nu),
            "ell": triple.ell, "rho": encode(triple.rho()),
            "c_mu_epsilon": encode(C * triple.mu * EPS),
            "leaves": triple.leaves, "tree": triple.tree}


def main() -> None:
    assert C > 1 > EPS >= 0 and C + EPS < 2
    a = Triple(F(1), C + EPS - 1, 1, "A", 1)
    x = combine(a, a)
    left_y = combine(x, x)
    right_y = combine(x, a)
    y = combine(left_y, right_y)
    z = combine(y, y)
    t = combine(z, z)
    assert t.rho() < 1
    assert C * t.mu * EPS < 1
    assert F(989, 1000) < t.rho() < F(990, 1000)
    assert F(893, 1000) < C * t.mu * EPS < F(894, 1000)
    # Independent second composition tree, reducing repeated-node dependence.
    second_tree = "(((((A,A),A),(A,A)),(A,A)),((((((A,A),A),A),(A,A)),(A,A)),((A,A),A)))"
    def evaluate_tree(node: object) -> Triple:
        if node == "A":
            return a
        assert isinstance(node, tuple) and len(node) == 2
        return combine(evaluate_tree(node[0]), evaluate_tree(node[1]))
    second = evaluate_tree(ast.literal_eval(second_tree.replace("A", "'A'")))
    assert second.leaves == 18 and second.rho() < 1 and C * second.mu * EPS < 1
    results = {
        "source": "Buss-Williams, Lemmas 7.13, 7.23, 7.12 and Theorem 9.18",
        "composition_notation": "B in node names means this script's max-combine; each use is checked as paper E followed by paper B",
        "c": encode(C), "epsilon": encode(EPS),
        "nodes": [record(name, triple) for name, triple in (
            ("A", a), ("X=B(A,A)", x), ("L=B(X,X)", left_y),
            ("R=B(X,A)", right_y), ("Y=B(L,R)", y),
            ("Z=B(Y,Y)", z), ("T=B(Z,Z)", t))],
        "master_condition_rho_lt_one": t.rho() < 1,
        "master_condition_c_mu_epsilon_lt_one": C * t.mu * EPS < 1,
        "rho_gap": encode(1 - t.rho()),
        "space_condition_gap": encode(1 - C * t.mu * EPS),
        "second_independent_tree": record("18-leaf certificate", second),
        "scope": "Exact finite achievable-triple derivation in the published inference system.",
    }
    destination = Path(__file__).with_name("buss_williams_certificate_results.json")
    destination.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"c": float(C), "epsilon": float(EPS),
                      "mu": float(t.mu), "nu": float(t.nu), "ell": t.ell,
                      "rho": float(t.rho()), "c_mu_epsilon": float(C * t.mu * EPS),
                      "leaves": t.leaves, "all_exact_assertions_passed": True,
                      "results": str(destination)}, indent=2))


if __name__ == "__main__":
    main()
