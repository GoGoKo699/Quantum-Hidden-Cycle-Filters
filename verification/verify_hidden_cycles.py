#!/usr/bin/env python3
"""Reproduce finite hidden-cycle checks with the Python standard library."""

import cmath
import itertools
import math
import random
from fractions import Fraction


TOLERANCE = 2e-11


def require(condition, problem):
    if not condition:
        raise AssertionError(problem)


def odd_twists(length):
    for prefix in itertools.product((-1, 1), repeat=length - 1):
        yield prefix + (-math.prod(prefix),)


def two_sheet_successor(signs):
    length = len(signs)
    return [
        2 * ((j + 1) % length) + (sheet ^ (sign < 0))
        for j, sign in enumerate(signs)
        for sheet in (0, 1)
    ]


def assert_single_cycle(permutation):
    visited = set()
    index = 0
    for _ in permutation:
        require(index not in visited, "cycle closed prematurely")
        visited.add(index)
        index = permutation[index]
    require(index == 0, "final step did not close the cycle")


def inverse_permutation(permutation):
    inverse = [0] * len(permutation)
    for source, destination in enumerate(permutation):
        inverse[destination] = source
    return inverse


def minus_inputs(length):
    """Columns are system sheet-minus inputs with fixed zero signal ancilla."""
    rows = [[0j] * length for _ in range(6 * length)]
    for j in range(length):
        rows[2 * j][j] = 1 / math.sqrt(2)
        rows[2 * j + 1][j] = -1 / math.sqrt(2)
    return rows


def known_gates(dimension, generator):
    """Use a dense deterministic fixture of complex unitary gate products."""
    phases = [cmath.exp(1j * generator.uniform(-math.pi, math.pi))
              for _ in range(dimension)]
    rotations = []
    for first in range(dimension):
        for second in range(first + 1, dimension):
            angle = generator.uniform(-math.pi, math.pi)
            rotations.append((first, second, math.cos(angle), math.sin(angle)))
    return phases, rotations


def apply_known_gates(rows, gates):
    phases, rotations = gates
    for index, phase in enumerate(phases):
        rows[index] = [phase * value for value in rows[index]]
    for first, second, cosine, sine in rotations:
        left, right = rows[first], rows[second]
        rows[first] = [cosine * x - sine * y for x, y in zip(left, right)]
        rows[second] = [sine * x + cosine * y for x, y in zip(left, right)]


def apply_select(rows, successor):
    dimension = len(successor)
    predecessor = inverse_permutation(successor)
    return (
        rows[:dimension]
        + [rows[dimension + j] for j in predecessor]
        + [rows[2 * dimension + j] for j in successor]
    )


def prefix_gauge(signs, seam):
    gauge = [1]
    for x, y in zip(signs[:-1], seam[:-1]):
        gauge.append(x * y * gauge[-1])
    return gauge


def average_gauge_twirl(length, queries, circuits):
    seam = [1] * (length - 1) + [-1]
    total = [[0j] * length for _ in range(length)]
    cases = 0
    for signs in odd_twists(length):
        successor = two_sheet_successor(signs)
        assert_single_cycle(successor)
        gauge = prefix_gauge(signs, seam)
        rows = minus_inputs(length)
        for gates in circuits[:queries]:
            apply_known_gates(rows, gates)
            rows = apply_select(rows, successor)
        apply_known_gates(rows, circuits[queries])
        for i in range(length):
            for j in range(length):
                block_entry = (rows[2 * i][j] - rows[2 * i + 1][j]) / math.sqrt(2)
                total[i][j] += gauge[i] * block_entry * gauge[j]
        cases += 1
    return [[entry / cases for entry in row] for row in total]


def twisted_conjugate(matrix):
    """Conjugate by the shift whose seam has a minus sign."""
    length = len(matrix)
    signs = [-1] + [1] * (length - 1)
    return [
        [signs[i] * signs[j] * matrix[(i - 1) % length][(j - 1) % length]
         for j in range(length)]
        for i in range(length)
    ]


def twist_translation_twirl(matrix):
    length = len(matrix)
    total = [[0j] * length for _ in range(length)]
    for _ in range(length):
        for i in range(length):
            for j in range(length):
                total[i][j] += matrix[i][j] / length
        matrix = twisted_conjugate(matrix)
    return total


def signed_power_entry(i, j, power, length):
    translated = j + power
    if i != translated % length:
        return 0
    return (-1) ** (translated // length)


def check_gauge_and_laurent():
    length = 7
    generator = random.Random(9217)
    circuits = [known_gates(6 * length, generator) for _ in range(4)]
    family_size = 2 ** (length - 1)
    for queries in range(4):
        gauge = average_gauge_twirl(length, queries, circuits)
        outside = [
            abs(gauge[i][j])
            for i in range(length)
            for j in range(length)
            if min((i - j) % length, (j - i) % length) > queries
        ]
        off_band = max(outside, default=0)
        require(off_band < TOLERANCE, f"off-band twirl residual {off_band}")
        translated = twist_translation_twirl(gauge)
        powers = range(-queries, queries + 1)
        coefficients = {
            power: sum(signed_power_entry((j + power) % length, j, power, length)
                       * translated[(j + power) % length][j]
                       for j in range(length)) / length
            for power in powers
        }
        residual = max(
            abs(translated[i][j] - sum(
                coefficients[power] * signed_power_entry(i, j, power, length)
                for power in powers
            ))
            for i in range(length)
            for j in range(length)
        )
        require(residual < TOLERANCE, f"Laurent reconstruction residual {residual}")
        if queries == 1:
            require(sum(map(abs, coefficients.values())) <= 1 + TOLERANCE,
                    "one-query coefficient l1 bound failed")
        print(f"q={queries}: {family_size} hidden cycles, "
              f"off-band {off_band:.3g}, Laurent residual {residual:.3g}")


def exact_step(distribution, successor, probability):
    result = [Fraction(0) for _ in successor]
    for label, mass in enumerate(distribution):
        result[successor[label]] += probability * mass
        result[label] += (1 - probability) * distribution[successor[label]]
    return result


def check_weighted_shifts():
    # The positions in this fixture deliberately differ from the label order.
    cycle = [3, 8, 0, 4, 2, 9, 6, 1, 10, 5, 7]
    successor = [0] * len(cycle)
    for previous, following in zip(cycle, cycle[1:] + cycle[:1]):
        successor[previous] = following
    assert_single_cycle(successor)
    time = 13
    probability = Fraction(3, 5)
    weights = {
        2 * j - time: math.comb(time, j) * probability ** j
        * (1 - probability) ** (time - j)
        for j in range(time + 1)
    }
    for start_position, start in enumerate(cycle):
        initial = [Fraction(0) for _ in cycle]
        initial[start] = Fraction(1)
        reference = initial
        for _ in range(time):
            reference = exact_step(reference, successor, probability)
        for radius in (0, 3, 8, time):
            selected = [Fraction(0) for _ in cycle]
            for exponent, weight in weights.items():
                if abs(exponent) <= radius:
                    selected[cycle[(start_position + exponent) % len(cycle)]] += weight
            missing = [exact - kept for exact, kept in zip(reference, selected)]
            tail = sum(weight for exponent, weight in weights.items()
                       if abs(exponent) > radius)
            require(all(mass >= 0 for mass in missing), "negative omitted weight")
            require(sum(missing) == tail, "weighted shift does not give the stated tail")
            if radius == time:
                require(selected == reference, "untruncated shift expansion is wrong")
    print("Exact rational Laurent and truncation checks passed on 11 hidden labels")


def binomial_weights(time, probability):
    if probability == 0 or probability == 1:
        return {time if probability else -time: 1.0}
    log_p = math.log(probability)
    log_q = math.log1p(-probability)
    log_factorial = math.lgamma(time + 1)
    return {
        2 * count - time: math.exp(
            log_factorial - math.lgamma(count + 1) - math.lgamma(time - count + 1)
            + count * log_p + (time - count) * log_q
        )
        for count in range(time + 1)
    }


def antiperiodic_grid(length):
    return [cmath.exp(1j * math.pi * (2 * j + 1) / length) for j in range(length)]


def fejer(z, width):
    if abs(1 - z) < TOLERANCE:
        return float(width)
    return abs((1 - z ** width) / (1 - z)) ** 2 / width


def check_fejer_case(time, probability, offset, strong=False):
    mean = (2 * probability - 1) * time
    if strong:
        width = math.ceil(8 * math.sqrt(time))
        center = round(mean)
    else:
        width = math.isqrt(time)
        center = math.ceil(mean + offset + math.sqrt(time))
    grid = antiperiodic_grid(4 * time + 1)
    require(time + abs(center) + width < len(grid), "test frequencies would wrap")
    multiplier = [z ** -center * fejer(z, width) for z in grid]
    require(abs(sum(map(abs, multiplier)) / len(grid) - 1) < TOLERANCE,
            "Fejer kernel does not have mean one")
    direct = sum(
        weight * (1 - abs(k - center) / width)
        for k, weight in binomial_weights(time, probability).items()
        if abs(k - center) < width
    )
    spectral = sum(
        factor * (probability * z + (1 - probability) * z.conjugate()) ** time
        for factor, z in zip(multiplier, grid)
    ) / len(grid)
    require(abs(direct - spectral) < TOLERANCE,
            f"Fejer grid pairing differs from binomial sum: {abs(direct - spectral)}")
    test_degree = center - width
    # Probe the constant and both degree extremes of the annihilated space.
    for frequency in {0, test_degree, -test_degree}:
        require(abs(frequency) <= center - width, "test degree overlaps the witness")
        paired = sum(factor * z ** frequency for factor, z in zip(multiplier, grid))
        require(abs(paired / len(grid)) < TOLERANCE, "Fejer did not annihilate frequency")
    print(f"t={time}, p={probability:g}: Fejer weight {direct:.8g}, "
          f"grid residual {abs(direct - spectral):.3g}")


def main():
    check_gauge_and_laurent()
    check_weighted_shifts()
    for time, probability, offset in [(64, 0.5, 0), (160, 0.57, 9),
                                     (256, 0.75, 16), (1024, 0.75, 64),
                                     (4096, 0.5, 256)]:
        check_fejer_case(time, probability, offset)
    check_fejer_case(4096, 0.96, 0, strong=True)
    check_fejer_case(4096, 1.0, 0, strong=True)


if __name__ == "__main__":
    main()
