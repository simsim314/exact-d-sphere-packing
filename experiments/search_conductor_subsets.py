#!/usr/bin/env python3
"""Search small divisor subsets for asymptotically controlled supports."""

from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from src.cyclotomic_cuts import CyclotomicOrderModel, factor_integer


def divisors(n: int) -> list[int]:
    values = [1]
    for p, exponent in factor_integer(n).items():
        values = [value * p**power for value in values for power in range(exponent + 1)]
    return sorted(values)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("conductor", type=int)
    parser.add_argument("--max-components", type=int, default=10)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument(
        "--require-one", action=argparse.BooleanOptionalAction, default=True
    )
    parser.add_argument("--optimize-scales", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    all_divisors = divisors(args.conductor)
    required = {args.conductor}
    if args.require_one:
        required.add(1)
    optional = [value for value in all_divisors if value not in required]

    candidates: list[tuple[float, float, tuple[int, ...], tuple[int, ...]]] = []
    minimum_size = len(required)
    maximum_size = min(args.max_components, len(all_divisors))
    for size in range(minimum_size, maximum_size + 1):
        for extra in itertools.combinations(optional, size - minimum_size):
            conductors = tuple(sorted((*required, *extra)))
            model = CyclotomicOrderModel(conductors)
            if args.optimize_scales:
                worst_rate, _, worst = model.optimized_asymptotic_support_rate()
            else:
                records = [model.support_record(mask) for mask in model.masks()]
                worst = max(
                    records, key=lambda record: record.asymptotic_log_rate_per_rank
                )
                worst_rate = worst.asymptotic_log_rate_per_rank
            candidates.append(
                (
                    worst_rate,
                    -model.symmetry_efficiency,
                    conductors,
                    model.describe_mask(worst.mask),
                )
            )

    candidates.sort()
    print(
        f"searched={len(candidates)} conductor={args.conductor} "
        f"divisors={len(all_divisors)}"
    )
    print("best by worst asymptotic support rate:")
    for worst_rate, negative_efficiency, conductors, worst_support in candidates[: args.top]:
        print(
            f"  worst_rate={worst_rate:.9f} "
            f"efficiency={-negative_efficiency:.9f} "
            f"nodes={conductors} worst_support={worst_support}"
        )

    feasible = [candidate for candidate in candidates if candidate[0] <= 0.0]
    feasible.sort(key=lambda candidate: candidate[1])
    print("best efficiency among nonpositive-rate candidates:")
    for worst_rate, negative_efficiency, conductors, worst_support in feasible[: args.top]:
        print(
            f"  efficiency={-negative_efficiency:.9f} "
            f"worst_rate={worst_rate:.9f} "
            f"nodes={conductors} worst_support={worst_support}"
        )


if __name__ == "__main__":
    main()
