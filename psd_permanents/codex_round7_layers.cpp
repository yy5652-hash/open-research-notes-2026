// Closed-box certificate for the normalized five-vertex graph in CODEX_ROUND7.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
using Edges = std::array<int, 10>;
constexpr int mesh = 192;
constexpr Integer unit = 1000000;

constexpr Integer power(Integer base, int exponent) {
    return exponent == 0 ? 1 : base * power(base, exponent - 1);
}
constexpr Integer denominator = power(mesh, 5);

struct Term {
    std::array<int, 5> edges{};
    int degree = 0;
};

struct Subset {
    Edges inside{};
    Integer constant, slope;
};

std::array<int, 10> first, second, complement;
std::array<Subset, 32> subsets;
std::vector<Term> terms;
std::vector<std::pair<int, int>> matchings;
std::uint64_t visits = 0, excluded = 0, positive = 0;

void initialize() {
    int index[5][5]{};
    int e = 0;
    for (int i = 0; i < 5; ++i) {
        for (int j = i + 1; j < 5; ++j) {
            first[e] = i;
            second[e] = j;
            complement[e] = 31 ^ (1 << i) ^ (1 << j);
            index[i][j] = index[j][i] = e++;
        }
    }
    std::array<int, 5> permutation{0, 1, 2, 3, 4};
    do {
        Term term;
        for (int i = 0; i < 5; ++i) {
            if (permutation[i] != i)
                term.edges[term.degree++] = index[i][permutation[i]];
        }
        if (term.degree) terms.push_back(term);
    } while (std::next_permutation(permutation.begin(), permutation.end()));

    for (int mask = 1; mask < 32; ++mask) {
        auto &s = subsets[mask];
        const int n = __builtin_popcount(static_cast<unsigned>(mask));
        // (1 + n*3/13)/(1+3/13)^n and 2/(1+3/13)^n, rounded down.
        s.constant = unit * (13 + 3*n) * power(13, n-1) / power(16, n);
        s.slope = 2 * unit * power(13, n) / power(16, n);
        for (int edge = 0; edge < 10; ++edge)
            s.inside[edge] = (mask >> first[edge]) & (mask >> second[edge]) & 1;
    }
    for (int x = 0; x < 10; ++x) {
        for (int y = x+1; y < 10; ++y) {
            if (subsets[complement[x]].inside[y]) matchings.emplace_back(x, y);
        }
    }
    if (terms.size() != 119 || matchings.size() != 15) std::abort();
}

bool tighten(Edges &low, Edges &high) {
    // Lexicographic edge order is 01,02,03,04,12,13,14,23,24,34.
    for (int e = 1; e < 10; ++e) {
        high[e] = std::min(high[e], high[0]);
        low[0] = std::max(low[0], low[e]);
    }
    for (int e = 2; e <= 6; ++e) {
        high[e] = std::min(high[e], high[1]);
        low[1] = std::max(low[1], low[e]);
    }
    high[3] = std::min(high[3], high[2]);
    low[2] = std::max(low[2], low[3]);

    std::array<int, 5> row{};
    for (int e = 0; e < 10; ++e) {
        row[first[e]] += low[e];
        row[second[e]] += low[e];
    }
    for (int e = 0; e < 10; ++e) {
        high[e] = std::min({high[e], mesh - row[first[e]] + low[e],
                            mesh - row[second[e]] + low[e]});
        if (high[e] < low[e]) return false;
    }
    return true;
}

Integer permanent_upper(const Edges &high) {
    Integer sum = denominator;
    for (const auto &term : terms) {
        Integer value = power(mesh, 5 - term.degree);
        for (int i = 0; i < term.degree; ++i) value *= high[term.edges[i]];
        sum += value;
    }
    // sum <= 120*mesh^5. Widen the multiplication before taking the ceiling.
    return (static_cast<__int128>(sum) * unit + denominator - 1) / denominator;
}

Integer subset_lower(int mask, const Edges &low) {
    const auto &s = subsets[mask];
    int mass = 0;
    for (int e = 0; e < 10; ++e) mass += s.inside[e] * low[e];
    return std::max(unit, s.constant + s.slope * mass / mesh);
}

bool covers(const Edges &low, const Edges &high) {
    if (high[0] <= mesh/6) return true; // Analytic small-edge bound.
    const Integer upper = permanent_upper(high);
    if (subset_lower(31, low) > upper) return true;
    std::array<Integer,10> pair{};
    for (int e = 0; e < 10; ++e) {
        Integer w = low[e];
        pair[e] = unit + unit*w*(5*mesh + 4*w)/(4*mesh*mesh);
        if (pair[e] * subset_lower(complement[e], low) / unit > upper) return true;
    }
    for (auto [e, f] : matchings)
        if (pair[e] * pair[f] / unit > upper) return true;
    return false;
}

bool visit(Edges low, Edges high) {
    ++visits;
    if (!tighten(low, high)) {
        ++excluded;
        return true;
    }
    if (covers(low, high)) {
        ++positive;
        return true;
    }
    int widest = 0;
    for (int e = 1; e < 10; ++e)
        if (high[e] - low[e] > high[widest] - low[widest]) widest = e;
    if (high[widest] - low[widest] <= 1) {
        std::cout << "Unresolved closed box\n";
        return false;
    }
    const int mid = (low[widest] + high[widest])/2;
    Edges left_high = high, right_low = low;
    left_high[widest] = right_low[widest] = mid;
    return visit(low, left_high) && visit(right_low, high);
}

int main() {
    initialize();
    Edges low{}, high{};
    high.fill(mesh);
    low[0] = mesh/6; // The analytic case also includes this endpoint.
    const bool ok = visit(low, high);
    std::cout << "scale " << mesh << " visited " << visits << " positive "
              << positive << " excluded " << excluded << "\n";
    return ok ? 0 : 1;
}
