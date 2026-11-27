from fractions import Fraction
from math import isqrt
from collections import Counter


def first_primes(count):
    primes = []
    candidate = 2
    while len(primes) < count:
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1)):
            primes.append(candidate)
        candidate += 1
    return [0, *primes]


def partitions(total, largest):
    if total == 0:
        yield ()
    else:
        for part in range(min(total, largest), 0, -1):
            for rest in partitions(total - part, part):
                yield (part, *rest)


def weight(parts, primes):
    value = Fraction(1)
    for part in parts:
        value /= primes[part]
    return value


def main():
    bound = 16
    primes = first_primes(bound)
    size = [Fraction(1)] + [Fraction(0)] * bound
    perimeter = [Fraction(0)] * (bound + 1)
    norm_perimeter = [Fraction(0)] * (bound + 1)
    max_size = ((bound + 1) ** 2) // 4
    for total in range(1, max_size + 1):
        for largest in range(1, min(bound, total) + 1):
            if total > largest * (bound + 1 - largest):
                continue
            for rest in bounded_parts(total - largest, largest, bound - largest):
                parts = (largest, *rest)
                part_weight = weight(parts, primes)
                perimeter[largest + len(rest)] += part_weight
                norm_perimeter[largest + len(rest)] += weight(parts, range(bound + 1))
                if total <= bound:
                    size[total] += part_weight

    kernel = [Fraction(0)] * (bound + 1)
    coeff = [Fraction(1)] + [Fraction(0)] * (bound - 1)
    perimeter_formula = [Fraction(0)] * (bound + 1)
    max_weight = Fraction(1)
    largest_part_formula = [Fraction(0)] * (bound + 1)
    for largest in range(1, bound + 1):
        prime = primes[largest]
        for multiple in range(largest, bound + 1, largest):
            kernel[multiple] += Fraction(largest, prime ** (multiple // largest))
        for length in range(1, bound - largest + 1):
            coeff[length] += coeff[length - 1] / prime
        for length in range(bound - largest + 1):
            perimeter_formula[largest + length] += coeff[length] / prime
        max_weight *= Fraction(prime, prime - 1)
        largest_part_formula[largest] = max_weight / prime

    for total in range(1, bound + 1):
        assert size[total] == sum(weight(parts, primes) for parts in partitions(total, total))
        assert total * size[total] == sum(kernel[index] * size[total - index] for index in range(1, total + 1))
        assert perimeter[total] == perimeter_formula[total], total
    assert size[14] > perimeter[14]
    assert perimeter[5] == Fraction(93846563, 174636000)
    assert largest_part_formula[5] == Fraction(7, 16) < perimeter[5]
    norm_coeff = [Fraction(1)] + [Fraction(0)] * bound
    norm_formula = [Fraction(0)] * (bound + 1)
    for largest in range(1, bound + 1):
        if largest > 1:
            for length in range(1, bound - largest + 1):
                norm_coeff[length] += norm_coeff[length - 1] / largest
        cumulative = Fraction(0)
        for length in range(bound - largest + 1):
            cumulative += norm_coeff[length]
            norm_formula[largest + length] += cumulative / largest
    assert norm_formula == norm_perimeter
    harmonic = Fraction(0)
    for total in range(1, bound + 1):
        assert 0 <= total - norm_perimeter[total] <= harmonic, total
        harmonic += Fraction(1, total)
    print('Exact rational checks for 1 <= n <= 16: size recurrence and perimeter identity agree with direct partition sums.')
    print('W_per(5) = 93846563/174636000 > 7/16 = W_max(5); W_size(14) > W_per(14).')
    print('On the same finite range, the reciprocal-norm perimeter deficit lies between zero and the (n-1)st harmonic sum.')
    for cap, power in [(1, 1), (2, 1), (3, 1), (None, 2), (None, 3)]:
        check_variant(cap, power, primes, 10)
    print('For 1 <= n <= 10, direct size and perimeter sums agree with the capped identities for M = 1, 2, 3 and with the supernorm-power identities for beta = 2, 3. For 1 <= n <= 5, the capped largest-part identities agree with direct sums.')


def check_variant(cap, power, primes, bound):
    divisors = [0, *(prime**power for prime in primes[1:])]
    def allowed(parts):
        return cap is None or max(Counter(parts).values(), default=0) <= cap
    size = [sum((weight(parts, divisors) for parts in partitions(total, total)
                 if allowed(parts)), Fraction(0)) for total in range(bound+1)]
    for total in range(1, bound+1):
        recurrence = Fraction(0)
        perimeter = Fraction(0)
        for largest in range(1, total+1):
            for repeats in range(1, total//largest+1):
                multiplier = -cap if cap is not None and repeats % (cap+1) == 0 else 1
                recurrence += multiplier * Fraction(largest, divisors[largest]**repeats) * size[total-largest*repeats]
            length = total-largest
            coeff = [Fraction(1)] + [Fraction(0)]*length
            for part in range(1, largest+1):
                remaining = length if cap is None else min(length, cap-int(part == largest))
                coeff = [sum((coeff[degree-repeats] / divisors[part]**repeats
                              for repeats in range(min(remaining, degree)+1)), Fraction(0))
                         for degree in range(length+1)]
            perimeter += coeff[length] / divisors[largest]
        direct = sum((weight((largest, *rest), divisors)
                      for largest in range(1, total+1)
                      for subtotal in range(largest*(total-largest)+1)
                      for rest in bounded_parts(subtotal, largest, total-largest)
                      if len(rest) == total-largest and allowed((largest, *rest))), Fraction(0))
        assert recurrence == total*size[total]
        assert direct == perimeter
        if cap is not None:
            largest_sum = Fraction(1, divisors[total])
            for part in range(1, total+1):
                largest_sum *= sum(Fraction(1, divisors[part]**repeats)
                                   for repeats in range(cap+1-int(part == total)))
            direct_max = sum((weight(parts, divisors)
                              for subtotal in range(total, cap*total*(total+1)//2+1)
                              for tail in bounded_parts(subtotal-total, total, cap*total-1)
                              if allowed(parts := (total, *tail))), Fraction(0)) if total <= 5 else None
            if direct_max is not None:
                assert largest_sum == direct_max


def bounded_parts(total, largest, capacity):
    if total == 0:
        yield ()
    elif capacity and total <= largest * capacity:
        minimum = (total + capacity - 1) // capacity
        for part in range(min(total, largest), minimum - 1, -1):
            for rest in bounded_parts(total - part, part, capacity - 1):
                yield (part, *rest)


if __name__ == '__main__':
    main()
