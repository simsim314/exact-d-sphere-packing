"""Exact support-covolume model for squarefree cyclotomic polynomial orders.

Let F = product_i Phi_{n_i} and R = Z[x]/(F).  The canonical embedding

    R -> direct_sum_i Z[zeta_{n_i}]

has index equal to the product of all pairwise cyclotomic resultants.  For a
support S, R intersected with the corresponding rational summand has index

    I_internal(S) * I_cross(S)

inside the product of the maximal cyclotomic orders on S.  This module
computes the resulting support covolumes after the full lattice is rescaled to
covolume vol(B_d).

The calculation is exact at the level of integer indices.  Floating point is
used only for logarithms and unit-ball volumes.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import reduce
from math import exp, gcd, lgamma, log, pi
from typing import Iterable, Iterator, Sequence

import numpy as np
from scipy.optimize import linprog


def factor_integer(n: int) -> dict[int, int]:
    """Return the prime factorization of a positive integer."""
    if n < 1:
        raise ValueError("n must be positive")
    factors: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def euler_phi(n: int) -> int:
    result = n
    for p in factor_integer(n):
        result -= result // p
    return result


def lcm(values: Iterable[int]) -> int:
    return reduce(lambda a, b: a // gcd(a, b) * b, values, 1)


def prime_power_ratio(a: int, b: int) -> tuple[int, int] | None:
    """Return (p, k) if max(a,b)/min(a,b) = p**k, otherwise None."""
    hi, lo = max(a, b), min(a, b)
    if hi == lo or hi % lo:
        return None
    quotient = hi // lo
    factors = factor_integer(quotient)
    if len(factors) != 1:
        return None
    return next(iter(factors.items()))


def cyclotomic_resultant(a: int, b: int) -> int:
    """Absolute resultant |Res(Phi_a, Phi_b)| for distinct conductors.

    Apostol's formula gives p**phi(min(a,b)) when the conductor ratio is a
    positive prime power and 1 otherwise.  The same formula includes the
    conductor 1 case because Phi_{p^k}(1) = p.
    """
    if a == b:
        raise ValueError("conductors must be distinct")
    ratio = prime_power_ratio(a, b)
    if ratio is None:
        return 1
    p, _ = ratio
    return p ** euler_phi(min(a, b))


def log_unit_ball_volume(dimension: int) -> float:
    if dimension < 0:
        raise ValueError("dimension must be nonnegative")
    if dimension == 0:
        return 0.0
    return 0.5 * dimension * log(pi) - lgamma(0.5 * dimension + 1.0)


@dataclass(frozen=True)
class ResultantEdge:
    i: int
    j: int
    prime: int
    exponent: int

    @property
    def log_index(self) -> float:
        return self.exponent * log(self.prime)


@dataclass(frozen=True)
class ModuleEdge:
    i: int
    j: int
    prime: int
    exponent_per_channel: int
    channels: int

    @property
    def log_index(self) -> float:
        return self.channels * self.exponent_per_channel * log(self.prime)


@dataclass(frozen=True)
class SupportRecord:
    mask: int
    dimension: int
    orbit_size: int
    log_internal_index: float
    log_cross_index: float
    log_expected_vectors: float
    log_expected_orbits: float
    asymptotic_log_rate_per_rank: float


class CyclotomicOrderModel:
    """Support model for (Z[x]/product Phi_n)^rank."""

    def __init__(self, conductors: Sequence[int], rank: int = 1):
        if rank < 1:
            raise ValueError("rank must be positive")
        if not conductors:
            raise ValueError("at least one conductor is required")
        if len(set(conductors)) != len(conductors):
            raise ValueError("conductors must be distinct")
        if any(n < 1 for n in conductors):
            raise ValueError("conductors must be positive")
        self.conductors = tuple(conductors)
        self.rank = rank
        self.degrees = tuple(euler_phi(n) for n in self.conductors)
        self.weights = tuple(rank * degree for degree in self.degrees)
        self.dimension = sum(self.weights)
        self.full_orbit = lcm(self.conductors)

        edges: list[ResultantEdge] = []
        for i, a in enumerate(self.conductors):
            for j in range(i + 1, len(self.conductors)):
                b = self.conductors[j]
                ratio = prime_power_ratio(a, b)
                if ratio is not None:
                    p, _ = ratio
                    exponent = euler_phi(min(a, b))
                    edges.append(ResultantEdge(i, j, p, exponent))
        self.edges = tuple(edges)
        self.log_full_index = rank * sum(edge.log_index for edge in edges)

    @property
    def component_count(self) -> int:
        return len(self.conductors)

    @property
    def symmetry_efficiency(self) -> float:
        """Generic orbit divided by total rational degree."""
        return self.full_orbit / sum(self.degrees)

    def masks(self, proper_only: bool = True) -> Iterator[int]:
        stop = (1 << self.component_count) - (1 if proper_only else 0)
        yield from range(1, stop)

    def support_record(self, mask: int) -> SupportRecord:
        full_mask = (1 << self.component_count) - 1
        if mask <= 0 or mask > full_mask:
            raise ValueError("mask must encode a nonempty support")

        indices = [i for i in range(self.component_count) if mask & (1 << i)]
        support_dimension = sum(self.weights[i] for i in indices)
        orbit_size = lcm(self.conductors[i] for i in indices)

        log_internal = 0.0
        log_cross = 0.0
        for edge in self.edges:
            in_i = bool(mask & (1 << edge.i))
            in_j = bool(mask & (1 << edge.j))
            if in_i and in_j:
                log_internal += edge.log_index
            elif in_i != in_j:
                log_cross += edge.log_index
        log_internal *= self.rank
        log_cross *= self.rank

        # The full order has covolume I_full^rank relative to the product of
        # maximal orders.  Rescale it by alpha so its covolume is vol(B_d).
        # The support intersection has pre-rescaling covolume
        # (I_internal(S) I_cross(S))^rank.
        log_alpha = (
            log_unit_ball_volume(self.dimension) - self.log_full_index
        ) / self.dimension
        log_support_covolume = (
            support_dimension * log_alpha + log_internal + log_cross
        )
        log_expected_vectors = (
            log_unit_ball_volume(support_dimension) - log_support_covolume
        )
        log_expected_orbits = log_expected_vectors - log(orbit_size)

        base_support_degree = support_dimension / self.rank
        base_total_degree = self.dimension / self.rank
        base_log_full_index = self.log_full_index / self.rank
        base_log_internal = log_internal / self.rank
        base_log_cross = log_cross / self.rank
        asymptotic_rate = (
            0.5
            * base_support_degree
            * log(base_total_degree / base_support_degree)
            + (base_support_degree / base_total_degree) * base_log_full_index
            - base_log_internal
            - base_log_cross
        )

        return SupportRecord(
            mask=mask,
            dimension=support_dimension,
            orbit_size=orbit_size,
            log_internal_index=log_internal,
            log_cross_index=log_cross,
            log_expected_vectors=log_expected_vectors,
            log_expected_orbits=log_expected_orbits,
            asymptotic_log_rate_per_rank=asymptotic_rate,
        )

    def worst_supports(self, limit: int = 10) -> list[SupportRecord]:
        records = [self.support_record(mask) for mask in self.masks()]
        records.sort(key=lambda record: record.log_expected_orbits, reverse=True)
        return records[:limit]

    def describe_mask(self, mask: int) -> tuple[int, ...]:
        return tuple(
            conductor
            for i, conductor in enumerate(self.conductors)
            if mask & (1 << i)
        )

    def optimized_asymptotic_support_rate(
        self,
    ) -> tuple[float, tuple[float, ...], SupportRecord]:
        """Minimize the worst leading support rate over component scalings.

        If component i is dilated in length by exp(x_i), its covolume is
        multiplied by exp(weight_i * x_i).  We impose

            sum_i weight_i * x_i = 0

        so the full covolume is unchanged.  A support S then has its leading
        log intensity reduced by sum_{i in S} degree_i * x_i per module rank.

        The final variable is the epigraph value t.  The result is the optimal
        t, the component log scales, and a support attaining the maximum up to
        numerical tolerance.
        """
        records = [self.support_record(mask) for mask in self.masks()]
        component_count = self.component_count
        objective = np.zeros(component_count + 1)
        objective[-1] = 1.0

        upper_rows = []
        upper_bounds = []
        for record in records:
            row = np.zeros(component_count + 1)
            for i, degree in enumerate(self.degrees):
                if record.mask & (1 << i):
                    row[i] = -degree
            row[-1] = -1.0
            upper_rows.append(row)
            upper_bounds.append(-record.asymptotic_log_rate_per_rank)

        equality = np.zeros((1, component_count + 1))
        equality[0, :component_count] = self.degrees
        result = linprog(
            objective,
            A_ub=np.asarray(upper_rows),
            b_ub=np.asarray(upper_bounds),
            A_eq=equality,
            b_eq=np.zeros(1),
            bounds=[(None, None)] * (component_count + 1),
            method="highs",
        )
        if not result.success:
            raise RuntimeError(f"component-scale LP failed: {result.message}")

        scales = tuple(float(value) for value in result.x[:component_count])

        def scaled_rate(record: SupportRecord) -> float:
            correction = sum(
                self.degrees[i] * scales[i]
                for i in range(component_count)
                if record.mask & (1 << i)
            )
            return record.asymptotic_log_rate_per_rank - correction

        worst = max(records, key=scaled_rate)
        return float(result.fun), scales, worst


class NonuniformCyclotomicModuleModel:
    """Finite normalized support model with component-dependent ranks.

    This models nested sums of polynomial orders for which an edge has one
    independent resultant channel for each paired copy.  The default number
    of channels is min(rank_i, rank_j).
    """

    def __init__(self, conductors: Sequence[int], ranks: Sequence[int]):
        if len(conductors) != len(ranks):
            raise ValueError("conductors and ranks must have the same length")
        if not conductors:
            raise ValueError("at least one conductor is required")
        if len(set(conductors)) != len(conductors):
            raise ValueError("conductors must be distinct")
        if any(n < 1 for n in conductors):
            raise ValueError("conductors must be positive")
        if any(rank < 0 for rank in ranks):
            raise ValueError("ranks must be nonnegative")
        if not any(ranks):
            raise ValueError("at least one rank must be positive")

        active = [i for i, rank in enumerate(ranks) if rank]
        self.conductors = tuple(conductors[i] for i in active)
        self.ranks = tuple(ranks[i] for i in active)
        self.degrees = tuple(euler_phi(n) for n in self.conductors)
        self.weights = tuple(
            degree * rank for degree, rank in zip(self.degrees, self.ranks)
        )
        self.dimension = sum(self.weights)
        self.full_orbit = lcm(self.conductors)

        edges: list[ModuleEdge] = []
        for i, a in enumerate(self.conductors):
            for j in range(i + 1, len(self.conductors)):
                b = self.conductors[j]
                ratio = prime_power_ratio(a, b)
                if ratio is None:
                    continue
                p, _ = ratio
                edges.append(
                    ModuleEdge(
                        i=i,
                        j=j,
                        prime=p,
                        exponent_per_channel=euler_phi(min(a, b)),
                        channels=min(self.ranks[i], self.ranks[j]),
                    )
                )
        self.edges = tuple(edges)
        self.log_full_index = sum(edge.log_index for edge in edges)

    @property
    def component_count(self) -> int:
        return len(self.conductors)

    @property
    def symmetry_efficiency(self) -> float:
        return self.full_orbit / sum(self.degrees)

    def masks(self, proper_only: bool = True) -> Iterator[int]:
        stop = (1 << self.component_count) - (1 if proper_only else 0)
        yield from range(1, stop)

    def describe_mask(self, mask: int) -> tuple[int, ...]:
        return tuple(
            conductor
            for i, conductor in enumerate(self.conductors)
            if mask & (1 << i)
        )

    def support_record(self, mask: int) -> SupportRecord:
        full_mask = (1 << self.component_count) - 1
        if mask <= 0 or mask > full_mask:
            raise ValueError("mask must encode a nonempty support")
        indices = [i for i in range(self.component_count) if mask & (1 << i)]
        support_dimension = sum(self.weights[i] for i in indices)
        orbit_size = lcm(self.conductors[i] for i in indices)

        log_internal = 0.0
        log_cross = 0.0
        for edge in self.edges:
            in_i = bool(mask & (1 << edge.i))
            in_j = bool(mask & (1 << edge.j))
            if in_i and in_j:
                log_internal += edge.log_index
            elif in_i != in_j:
                log_cross += edge.log_index

        log_alpha = (
            log_unit_ball_volume(self.dimension) - self.log_full_index
        ) / self.dimension
        log_support_covolume = (
            support_dimension * log_alpha + log_internal + log_cross
        )
        log_expected_vectors = (
            log_unit_ball_volume(support_dimension) - log_support_covolume
        )
        log_expected_orbits = log_expected_vectors - log(orbit_size)
        return SupportRecord(
            mask=mask,
            dimension=support_dimension,
            orbit_size=orbit_size,
            log_internal_index=log_internal,
            log_cross_index=log_cross,
            log_expected_vectors=log_expected_vectors,
            log_expected_orbits=log_expected_orbits,
            asymptotic_log_rate_per_rank=float("nan"),
        )

    def optimized_log_expected_orbit_bound(
        self,
    ) -> tuple[float, tuple[float, ...], SupportRecord]:
        """Minimize the largest finite-rank log expected orbit contribution."""
        records = [self.support_record(mask) for mask in self.masks()]
        component_count = self.component_count
        objective = np.zeros(component_count + 1)
        objective[-1] = 1.0
        rows = []
        bounds = []
        for record in records:
            row = np.zeros(component_count + 1)
            for i, weight in enumerate(self.weights):
                if record.mask & (1 << i):
                    row[i] = -weight
            row[-1] = -1.0
            rows.append(row)
            bounds.append(-record.log_expected_orbits)

        equality = np.zeros((1, component_count + 1))
        equality[0, :component_count] = self.weights
        result = linprog(
            objective,
            A_ub=np.asarray(rows),
            b_ub=np.asarray(bounds),
            A_eq=equality,
            b_eq=np.zeros(1),
            bounds=[(None, None)] * (component_count + 1),
            method="highs",
        )
        if not result.success:
            raise RuntimeError(f"component-scale LP failed: {result.message}")
        scales = tuple(float(value) for value in result.x[:component_count])

        def scaled_log(record: SupportRecord) -> float:
            return record.log_expected_orbits - sum(
                self.weights[i] * scales[i]
                for i in range(component_count)
                if record.mask & (1 << i)
            )

        worst = max(records, key=scaled_log)
        return float(result.fun), scales, worst


def expected_orbit_count_upper(records: Iterable[SupportRecord]) -> float:
    """Return sum exp(log expected orbit count), allowing overflow."""
    total = 0.0
    for record in records:
        try:
            total += exp(record.log_expected_orbits)
        except OverflowError:
            return float("inf")
    return total
