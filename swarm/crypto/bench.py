#!/usr/bin/env python3
"""Measured cryptanalysis bench: what breaks, what does not, and the cost curve.

Every row is a real run on this machine.  The fault attacks and the nonce reuse
recover real keys; the SHA-256 row measures diffusion by round count; the
factoring row measures Pollard rho growth and extrapolates it to 2048 bits.
"""

import math
import random
import subprocess
import sys
import time
from pathlib import Path

SCRIPT_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPT_DIRECTORY.parent.parent

SHA256_K = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1,
    0x923F82A4, 0xAB1C5ED5, 0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174, 0xE49B69C1, 0xEFBE4786,
    0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147,
    0x06CA6351, 0x14292967, 0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85, 0xA2BFE8A1, 0xA81A664B,
    0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A,
    0x5B9CCA4F, 0x682E6FF3, 0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]

SHA256_INITIAL_STATE = [
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
]


def rotate_right(value, amount):
    return ((value >> amount) | (value << (32 - amount))) & 0xFFFFFFFF


def sha256_compress(state, block_words, rounds):
    """Compress one 64-byte block using only the first `rounds` rounds."""
    schedule = list(block_words)
    for index in range(16, 64):
        small_sigma_0 = (
            rotate_right(schedule[index - 15], 7)
            ^ rotate_right(schedule[index - 15], 18)
            ^ (schedule[index - 15] >> 3)
        )
        small_sigma_1 = (
            rotate_right(schedule[index - 2], 17)
            ^ rotate_right(schedule[index - 2], 19)
            ^ (schedule[index - 2] >> 10)
        )
        schedule.append(
            (schedule[index - 16] + small_sigma_0 + schedule[index - 7] + small_sigma_1)
            & 0xFFFFFFFF
        )
    a, b, c, d, e, f, g, h = state
    for index in range(rounds):
        big_sigma_1 = (
            rotate_right(e, 6) ^ rotate_right(e, 11) ^ rotate_right(e, 25)
        )
        choose = (e & f) ^ ((~e) & g)
        temporary_1 = (
            h + big_sigma_1 + choose + SHA256_K[index] + schedule[index]
        ) & 0xFFFFFFFF
        big_sigma_0 = (
            rotate_right(a, 2) ^ rotate_right(a, 13) ^ rotate_right(a, 22)
        )
        majority = (a & b) ^ (a & c) ^ (b & c)
        temporary_2 = (big_sigma_0 + majority) & 0xFFFFFFFF
        h, g, f, e, d, c, b, a = (
            g, f, e, (d + temporary_1) & 0xFFFFFFFF,
            c, b, a, (temporary_1 + temporary_2) & 0xFFFFFFFF,
        )
    return [
        (state[0] + a) & 0xFFFFFFFF,
        (state[1] + b) & 0xFFFFFFFF,
        (state[2] + c) & 0xFFFFFFFF,
        (state[3] + d) & 0xFFFFFFFF,
        (state[4] + e) & 0xFFFFFFFF,
        (state[5] + f) & 0xFFFFFFFF,
        (state[6] + g) & 0xFFFFFFFF,
        (state[7] + h) & 0xFFFFFFFF,
    ]


def hamming_weight(value):
    return bin(value).count("1")


def measure_diffusion(rounds, sample_count=20):
    """Mean output difference weight for a one-bit input difference."""
    random_generator = random.Random(0x5EED)
    total_weight = 0
    for _ in range(sample_count):
        message = [random_generator.getrandbits(32) for _ in range(16)]
        flipped = list(message)
        flipped[0] ^= 0x80000000
        first_state = sha256_compress(SHA256_INITIAL_STATE, message, rounds)
        second_state = sha256_compress(SHA256_INITIAL_STATE, flipped, rounds)
        total_weight += sum(
            hamming_weight(left ^ right)
            for left, right in zip(first_state, second_state)
        )
    return total_weight / sample_count


def is_probable_prime(candidate):
    """Deterministic Miller-Rabin for values below 2^64."""
    if candidate < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for prime in small_primes:
        if candidate % prime == 0:
            return candidate == prime
    remainder = candidate - 1
    power_of_two = 0
    while remainder % 2 == 0:
        remainder //= 2
        power_of_two += 1
    for base in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if base % candidate == 0:
            continue
        value = pow(base, remainder, candidate)
        if value in (1, candidate - 1):
            continue
        for _ in range(power_of_two - 1):
            value = pow(value, 2, candidate)
            if value == candidate - 1:
                break
        else:
            return False
    return True


def random_prime(bit_length, random_generator):
    while True:
        candidate = random_generator.getrandbits(bit_length) | (1 << (bit_length - 1)) | 1
        if is_probable_prime(candidate):
            return candidate


def pollard_rho(composite, random_generator):
    """Brent's variant, returning a nontrivial factor and the iteration count."""
    if composite % 2 == 0:
        return 2, 0
    while True:
        constant = random_generator.randrange(1, composite)
        value = random_generator.randrange(0, composite)
        tortoise = value
        hare = value
        power = 1
        cycle_length = 0
        iterations = 0
        while True:
            if power == cycle_length:
                tortoise = hare
                power *= 2
                cycle_length = 0
            hare = (hare * hare + constant) % composite
            cycle_length += 1
            iterations += 1
            divisor = math.gcd(abs(tortoise - hare), composite)
            if divisor == 1:
                continue
            if divisor != composite:
                return divisor, iterations
            break


def measure_factoring(bit_sizes=(32, 40, 48, 56), samples=3):
    """Median wall time and iterations to factor a semiprime of each size."""
    random_generator = random.Random(0xFAC70)
    rows = []
    for bit_size in bit_sizes:
        durations = []
        iteration_counts = []
        for _ in range(samples):
            first_prime = random_prime(bit_size // 2, random_generator)
            second_prime = random_prime(bit_size // 2, random_generator)
            composite = first_prime * second_prime
            started = time.perf_counter()
            factor, iterations = pollard_rho(composite, random_generator)
            durations.append(time.perf_counter() - started)
            iteration_counts.append(iterations)
            if composite % factor != 0:
                raise RuntimeError("Pollard rho returned a non-factor")
        durations.sort()
        iteration_counts.sort()
        rows.append((bit_size, durations[len(durations) // 2], iteration_counts[len(iteration_counts) // 2]))
    return rows


def fit_exponent(rows):
    """Least-squares slope of log2(iterations) against modulus bits.

    Pollard rho costs about sqrt of the smallest factor, so the slope should
    land near 0.25 bits per modulus bit.  The slope is the extrapolation unit.
    """
    xs = [float(row[0]) for row in rows]
    ys = [math.log2(max(row[2], 1)) for row in rows]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    denominator = sum((x - mean_x) ** 2 for x in xs)
    return numerator / denominator


def run_benchmark_script(script_path):
    """Run one of the existing key-recovery fixtures and report its verdict."""
    started = time.perf_counter()
    result = subprocess.run(
        [sys.executable, str(script_path)],
        capture_output=True,
        text=True,
    )
    duration = time.perf_counter() - started
    verdict = "PASS" if result.returncode == 0 and "PASS" in result.stdout else "FAIL"
    return verdict, duration


def main():
    print("attack                              verdict   measured cost")
    print("-" * 66)

    aes_started = time.perf_counter()
    aes_result = subprocess.run(
        [sys.executable, str(SCRIPT_DIRECTORY / "aes_dfa.py")],
        capture_output=True,
        text=True,
    )
    aes_duration = time.perf_counter() - aes_started
    aes_verdict = "PASS" if aes_result.returncode == 0 else "FAIL"
    print(f"AES-128 DFA, 8 faults               {aes_verdict:7}   {aes_duration:6.2f} s")

    for name, script_name in [
        ("RSA-2048 Bellcore fault", "rsa2048_fault.py"),
        ("DSA-2048 nonce reuse", "dss_nonce_reuse.py"),
    ]:
        verdict, duration = run_benchmark_script(
            REPOSITORY_ROOT / "swarm" / "benchmarks" / script_name
        )
        print(f"{name:35} {verdict:7}   {duration:6.2f} s")

    print()
    print("SHA-256 diffusion, one-bit input difference")
    for rounds in (4, 8, 12, 16, 24, 32, 64):
        weight = measure_diffusion(rounds)
        note = "random-like" if weight > 100 else "structured"
        print(f"  {rounds:2} rounds: mean output weight {weight:6.1f} / 256  {note}")

    print()
    factoring_rows = measure_factoring()
    print("Pollard rho factoring growth")
    for bit_size, duration, iterations in factoring_rows:
        print(
            f"  {bit_size:2}-bit semiprime: {duration:6.3f} s, "
            f"{iterations:8d} iterations"
        )
    exponent = fit_exponent(factoring_rows)
    extrapolated_log2 = exponent * 2048
    print(
        f"  fitted growth {exponent:.3f} bits of work per modulus bit; "
        f"at 2048 bits that is 2^{extrapolated_log2:.0f} iterations"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
