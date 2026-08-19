#!/usr/bin/env python3
"""Exhaustive support audit for small conductor architectures."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from src.cyclotomic_cuts import (
    CyclotomicOrderModel,
    expected_orbit_count_upper,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("conductors", nargs="+", type=int)
    parser.add_argument("--rank", type=int, default=1)
    parser.add_argument("--limit", type=int, default=10)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    model = CyclotomicOrderModel(args.conductors, rank=args.rank)
    records = [model.support_record(mask) for mask in model.masks()]
    print(f"conductors={model.conductors}")
    print(f"rank={model.rank}")
    print(f"dimension={model.dimension}")
    print(f"full_orbit={model.full_orbit}")
    print(f"symmetry_efficiency={model.symmetry_efficiency:.12g}")
    print(f"log_full_index={model.log_full_index:.12g}")
    optimized_rate, scales, optimized_worst = model.optimized_asymptotic_support_rate()
    print(f"optimized_asymptotic_rate={optimized_rate:.12g}")
    print(f"optimized_log_scales={scales}")
    print(f"optimized_worst_support={model.describe_mask(optimized_worst.mask)}")
    print(f"proper_support_orbit_sum={expected_orbit_count_upper(records):.12g}")
    print("worst proper supports:")
    for record in model.worst_supports(args.limit):
        support = model.describe_mask(record.mask)
        print(
            f"  support={support} dim={record.dimension} "
            f"orbit={record.orbit_size} "
            f"log_E_orbits={record.log_expected_orbits:.8f} "
            f"asymptotic_rate={record.asymptotic_log_rate_per_rank:.8f} "
            f"log_internal={record.log_internal_index:.8f} "
            f"log_cross={record.log_cross_index:.8f}"
        )


if __name__ == "__main__":
    main()
