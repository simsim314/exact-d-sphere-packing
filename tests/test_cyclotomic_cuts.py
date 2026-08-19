from math import isclose, log

from src.cyclotomic_cuts import (
    CyclotomicOrderModel,
    NonuniformCyclotomicModuleModel,
    cyclotomic_resultant,
    euler_phi,
    prime_power_ratio,
)


def test_phi() -> None:
    assert euler_phi(1) == 1
    assert euler_phi(2) == 1
    assert euler_phi(30) == 8
    assert euler_phi(210) == 48


def test_prime_power_ratio() -> None:
    assert prime_power_ratio(3, 75) == (5, 2)
    assert prime_power_ratio(12, 60) == (5, 1)
    assert prime_power_ratio(6, 30) == (5, 1)
    assert prime_power_ratio(6, 42) == (7, 1)
    assert prime_power_ratio(6, 90) is None


def test_apostol_resultant_formula() -> None:
    assert cyclotomic_resultant(1, 8) == 2
    assert cyclotomic_resultant(3, 75) == 5 ** euler_phi(3)
    assert cyclotomic_resultant(6, 30) == 5 ** euler_phi(6)
    assert cyclotomic_resultant(6, 90) == 1


def test_two_component_index_and_orbits() -> None:
    model = CyclotomicOrderModel([1, 5], rank=3)
    assert model.dimension == 15
    assert model.full_orbit == 5
    assert isclose(model.log_full_index, 3 * log(5))

    trivial = model.support_record(0b01)
    faithful = model.support_record(0b10)
    assert trivial.dimension == 3
    assert trivial.orbit_size == 1
    assert faithful.dimension == 12
    assert faithful.orbit_size == 5
    assert isclose(trivial.log_cross_index, 3 * log(5))
    assert isclose(faithful.log_cross_index, 3 * log(5))


def test_internal_and_cross_edges() -> None:
    model = CyclotomicOrderModel([1, 3, 15], rank=1)
    # Edges are 1--3 and 3--15; 1--15 has non-prime-power ratio.
    assert len(model.edges) == 2
    support = model.support_record(0b011)
    assert isclose(support.log_internal_index, log(3))
    assert isclose(support.log_cross_index, euler_phi(3) * log(5))


def test_tensorized_resultants_have_degree_weighted_fibers() -> None:
    # Two admissible factors with disjoint prime sets:
    # (b_1,p_1)=(3,19) and (b_2,p_2)=(5,31).
    factor_1 = (1, 19, 3 * 19)
    factor_2 = (1, 31, 5 * 31)
    conductors = tuple(u * v for u in factor_1 for v in factor_2)
    model = CyclotomicOrderModel(conductors)

    degree_1 = sum(euler_phi(n) for n in factor_1)
    degree_2 = sum(euler_phi(n) for n in factor_2)
    index_1 = log(19) + euler_phi(19) * log(3)
    index_2 = log(31) + euler_phi(31) * log(5)

    assert isclose(
        model.log_full_index,
        degree_2 * index_1 + degree_1 * index_2,
    )
    assert not isclose(model.log_full_index, 3 * (index_1 + index_2))

    # The cylinder {1} x X_2 has all factor-2 edges internally and the
    # factor-1 edge 1--19 crossing once with total fiber weight degree_2.
    cylinder_mask = sum(
        1 << conductors.index(v)
        for v in factor_2
    )
    cylinder = model.support_record(cylinder_mask)
    assert isclose(
        cylinder.log_internal_index + cylinder.log_cross_index,
        degree_2 * log(19) + index_2,
    )


def test_asymptotic_rate_matches_large_rank() -> None:
    model = CyclotomicOrderModel([1, 2, 6, 30], rank=10_000)
    record = model.support_record(0b1000)
    assert abs(
        record.log_expected_vectors / model.rank
        - record.asymptotic_log_rate_per_rank
    ) < 0.01


def test_scale_optimization_respects_complement_lower_bound() -> None:
    model = CyclotomicOrderModel([1, 5])
    first = model.support_record(0b01)
    second = model.support_record(0b10)
    optimum, scales, _ = model.optimized_asymptotic_support_rate()
    assert isclose(sum(d * x for d, x in zip(model.degrees, scales)), 0.0, abs_tol=1e-8)
    assert optimum + 1e-8 >= 0.5 * (
        first.asymptotic_log_rate_per_rank
        + second.asymptotic_log_rate_per_rank
    )


def test_nonuniform_module_has_exact_dimension_and_channel_counts() -> None:
    model = NonuniformCyclotomicModuleModel([1, 19, 133], [5, 100, 100])
    assert model.dimension == 5 + 18 * 100 + 108 * 100
    assert model.full_orbit == 133
    edge_by_pair = {
        (model.conductors[edge.i], model.conductors[edge.j]): edge
        for edge in model.edges
    }
    assert edge_by_pair[(1, 19)].channels == 5
    assert edge_by_pair[(19, 133)].channels == 100


def test_nonuniform_scale_lp_preserves_total_covolume() -> None:
    model = NonuniformCyclotomicModuleModel([1, 19, 133], [7, 100, 100])
    _, scales, _ = model.optimized_log_expected_orbit_bound()
    assert isclose(
        sum(weight * scale for weight, scale in zip(model.weights, scales)),
        0.0,
        abs_tol=1e-7,
    )


def test_exact_module_residue_adds_only_trivial_copies() -> None:
    dimension = 1_000_000
    degree = 1 + 18 + 108
    rank, residue = divmod(dimension, degree)
    model = NonuniformCyclotomicModuleModel(
        [1, 19, 133],
        [rank + residue, rank, rank],
    )
    assert model.dimension == dimension
    assert all(edge.channels == rank for edge in model.edges)
