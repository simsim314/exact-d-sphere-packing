// Exhaustive necessary-cut audit for all divisor subsets of a squarefree M.
//
// Compile:
//   g++ -O3 -std=c++20 experiments/check_symmetric_cut_conservation.cpp \
//       -o tmp/check_symmetric_cut_conservation
//
// The program enumerates node sets V containing 1 and M, then checks every
// nontrivial support S subset V against the scale-invariant complementary-cut
// inequality from notes/directions/02_exact_cyclotomic_order_cut_model.md.

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

namespace {

std::vector<std::pair<std::int64_t, int>> factor(std::int64_t n) {
  std::vector<std::pair<std::int64_t, int>> result;
  for (std::int64_t p = 2; p * p <= n; p += (p == 2 ? 1 : 2)) {
    int exponent = 0;
    while (n % p == 0) {
      n /= p;
      ++exponent;
    }
    if (exponent) result.emplace_back(p, exponent);
  }
  if (n > 1) result.emplace_back(n, 1);
  return result;
}

std::int64_t phi(std::int64_t n) {
  std::int64_t result = n;
  for (const auto& [p, exponent] : factor(n)) {
    (void)exponent;
    result -= result / p;
  }
  return result;
}

std::vector<std::int64_t> divisors(std::int64_t n) {
  std::vector<std::int64_t> values{1};
  for (const auto& [p, exponent] : factor(n)) {
    const auto old = values;
    values.clear();
    std::int64_t power = 1;
    for (int k = 0; k <= exponent; ++k) {
      for (const auto value : old) values.push_back(value * power);
      power *= p;
    }
  }
  std::sort(values.begin(), values.end());
  return values;
}

bool is_prime(std::int64_t n) {
  if (n < 2) return false;
  for (std::int64_t p = 2; p * p <= n; ++p) {
    if (n % p == 0) return false;
  }
  return true;
}

long double entropy_threshold(long double s, long double total) {
  const long double complement = total - s;
  return 0.5L * s * std::log(total / s) +
         0.5L * complement * std::log(total / complement);
}

struct Edge {
  int i;
  int j;
  long double capacity;
};

}  // namespace

int main(int argc, char** argv) {
  if (argc != 2) {
    std::cerr << "usage: " << argv[0] << " SQUAREFREE_CONDUCTOR\n";
    return 2;
  }
  const std::int64_t conductor = std::strtoll(argv[1], nullptr, 10);
  for (const auto& [p, exponent] : factor(conductor)) {
    (void)p;
    if (exponent != 1) throw std::runtime_error("conductor must be squarefree");
  }

  const auto nodes = divisors(conductor);
  const int count = static_cast<int>(nodes.size());
  if (count > 24) {
    throw std::runtime_error("exhaustive audit is limited to at most 24 divisors");
  }
  std::vector<std::int64_t> weights(count);
  for (int i = 0; i < count; ++i) weights[i] = phi(nodes[i]);

  std::vector<Edge> edges;
  for (int i = 0; i < count; ++i) {
    for (int j = i + 1; j < count; ++j) {
      if (nodes[j] % nodes[i] != 0) continue;
      const auto ratio = nodes[j] / nodes[i];
      if (!is_prime(ratio)) continue;
      edges.push_back({i, j, static_cast<long double>(weights[i]) * std::log(ratio)});
    }
  }

  const std::uint64_t full = (std::uint64_t{1} << count) - 1;
  const std::uint64_t required = std::uint64_t{1} | (std::uint64_t{1} << (count - 1));
  std::uint64_t tested = 0;
  std::uint64_t feasible = 0;
  long double best_efficiency = 0.0L;
  std::uint64_t best_nodes = 0;
  long double smallest_violation = HUGE_VALL;
  std::uint64_t closest_nodes = 0;

  for (std::uint64_t chosen = required; chosen <= full; ++chosen) {
    if ((chosen & required) != required) continue;
    ++tested;
    long double total = 0.0L;
    for (int i = 0; i < count; ++i) {
      if (chosen & (std::uint64_t{1} << i)) total += weights[i];
    }

    bool passes = true;
    long double worst_violation = -HUGE_VALL;
    // Check one representative from each complementary support pair by
    // requiring that the least-significant chosen bit lie in the support.
    const auto anchor = chosen & (~chosen + 1);
    for (std::uint64_t support = chosen; support; support = (support - 1) & chosen) {
      if (support == chosen || !(support & anchor)) continue;
      long double support_weight = 0.0L;
      for (int i = 0; i < count; ++i) {
        if (support & (std::uint64_t{1} << i)) support_weight += weights[i];
      }
      long double capacity = 0.0L;
      for (const auto& edge : edges) {
        const bool in_i = support & (std::uint64_t{1} << edge.i);
        const bool in_j = support & (std::uint64_t{1} << edge.j);
        const bool chosen_i = chosen & (std::uint64_t{1} << edge.i);
        const bool chosen_j = chosen & (std::uint64_t{1} << edge.j);
        if (chosen_i && chosen_j && in_i != in_j) capacity += edge.capacity;
      }
      const long double violation = entropy_threshold(support_weight, total) - capacity;
      worst_violation = std::max(worst_violation, violation);
      if (violation > 1e-12L) {
        passes = false;
        break;
      }
    }

    if (passes) {
      ++feasible;
      const long double efficiency = static_cast<long double>(conductor) / total;
      if (efficiency > best_efficiency) {
        best_efficiency = efficiency;
        best_nodes = chosen;
      }
    } else if (worst_violation < smallest_violation) {
      smallest_violation = worst_violation;
      closest_nodes = chosen;
    }
  }

  auto print_set = [&](std::uint64_t mask) {
    std::cout << '(';
    bool first = true;
    for (int i = 0; i < count; ++i) {
      if (!(mask & (std::uint64_t{1} << i))) continue;
      if (!first) std::cout << ',';
      first = false;
      std::cout << nodes[i];
    }
    std::cout << ')';
  };

  std::cout << "conductor=" << conductor << " divisors=" << count
            << " tested_node_sets=" << tested << " feasible=" << feasible << "\n";
  std::cout << "best_efficiency=" << static_cast<double>(best_efficiency)
            << " best_nodes=";
  print_set(best_nodes);
  std::cout << "\nclosest_failed_nodes=";
  print_set(closest_nodes);
  std::cout << " smallest_observed_violation="
            << static_cast<double>(smallest_violation) << "\n";
}

