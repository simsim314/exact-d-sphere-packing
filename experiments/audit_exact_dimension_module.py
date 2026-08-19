#!/usr/bin/env python3
"""Audit the exact module A**R direct-sum Z**a in dimension d = C R + a."""

from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from src.cyclotomic_cuts import (
    NonuniformCyclotomicModuleModel,
    euler_phi,
)


def parse_pair(value: str) -> tuple[int, int]:
    left, right = value.split(":", 1)
    return int(left), int(right)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("dimension", type=int)
    parser.add_argument("pairs", nargs="+", type=parse_pair, help="prime pairs b:q")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    factor_nodes = [(1, q, b * q) for b, q in args.pairs]
    conductors = sorted(
        {
            prod
            for choices in itertools.product(*factor_nodes)
            for prod in [__import__("math").prod(choices)]
        }
    )
    total_degree = sum(euler_phi(n) for n in conductors)
    common_rank, residue_rank = divmod(args.dimension, total_degree)
    # A**R contributes rank R to every rational component.  The direct
    # summand Z**a contributes a additional copies only to conductor 1.
    ranks = [
        common_rank + residue_rank if n == 1 else common_rank
        for n in conductors
    ]
    model = NonuniformCyclotomicModuleModel(conductors, ranks)
    optimum, scales, worst = model.optimized_log_expected_orbit_bound()
    print(f"pairs={args.pairs}")
    print(f"components={model.component_count}")
    print(f"order_degree={total_degree}")
    print(f"common_nontrivial_rank={common_rank}")
    print(f"residue_rank={residue_rank}")
    print(f"trivial_rank={common_rank + residue_rank}")
    print(f"exact_dimension={model.dimension}")
    print(f"full_orbit={model.full_orbit}")
    print(f"unranked_symmetry_efficiency={model.symmetry_efficiency:.12g}")
    print(f"optimized_log_expected_orbit_bound={optimum:.12g}")
    print(f"worst_support={model.describe_mask(worst.mask)}")
    print(f"optimized_log_scales={scales}")


if __name__ == "__main__":
    main()
