#!/usr/bin/env python3
"""AES-128 differential fault analysis, end to end, with no third-party code.

A single-byte fault at the input of round 9 spreads to one column after
MixColumns and to four bytes of the ciphertext.  Four faults, one per column,
recover the whole last-round key and therefore the whole key schedule.

The fixture is self-contained: it generates a random key, encrypts, injects
faults, recovers the key from the faulty ciphertexts, and prints PASS only when
the recovered key equals the original key.
"""

import random
import sys


def build_sbox():
    """Build the AES substitution box from the GF(2^8) inverse and affine map."""
    def gf_multiply(left, right):
        product = 0
        for _ in range(8):
            if right & 1:
                product ^= left
            high_bit = left & 0x80
            left = (left << 1) & 0xFF
            if high_bit:
                left ^= 0x1B
            right >>= 1
        return product

    def gf_inverse(value):
        if value == 0:
            return 0
        result = 1
        for _ in range(254):
            result = gf_multiply(result, value)
        return result

    def rotate_left_byte(value, amount):
        return ((value << amount) | (value >> (8 - amount))) & 0xFF

    box = []
    for value in range(256):
        inverse = gf_inverse(value)
        mixed = (
            inverse
            ^ rotate_left_byte(inverse, 1)
            ^ rotate_left_byte(inverse, 2)
            ^ rotate_left_byte(inverse, 3)
            ^ rotate_left_byte(inverse, 4)
            ^ 0x63
        )
        box.append(mixed)
    return box


SBOX = build_sbox()
INV_SBOX = [0] * 256
for _value, _mapped in enumerate(SBOX):
    INV_SBOX[_mapped] = _value

ROUND_CONSTANTS = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]
MIX_COLUMNS_MATRIX = [
    [2, 3, 1, 1],
    [1, 2, 3, 1],
    [1, 1, 2, 3],
    [3, 1, 1, 2],
]
INV_MIX_COLUMNS_MATRIX = [
    [14, 11, 13, 9],
    [9, 14, 11, 13],
    [13, 9, 14, 11],
    [11, 13, 9, 14],
]


def gf_multiply(left, right):
    product = 0
    for _ in range(8):
        if right & 1:
            product ^= left
        high_bit = left & 0x80
        left = (left << 1) & 0xFF
        if high_bit:
            left ^= 0x1B
        right >>= 1
    return product


def gf_inverse(value):
    if value == 0:
        return 0
    result = 1
    for _ in range(254):
        result = gf_multiply(result, value)
    return result


def expand_key(key_bytes):
    """Return the eleven 16-byte round keys."""
    words = [list(key_bytes[4 * index:4 * index + 4]) for index in range(4)]
    for index in range(4, 44):
        temporary = words[index - 1][:]
        if index % 4 == 0:
            temporary = temporary[1:] + temporary[:1]
            temporary = [SBOX[byte_value] for byte_value in temporary]
            temporary[0] ^= ROUND_CONSTANTS[index // 4 - 1]
        words.append([
            words[index - 4][position] ^ temporary[position]
            for position in range(4)
        ])
    return [sum(words[4 * round_index:4 * round_index + 4], []) for round_index in range(11)]


def add_round_key(state, round_key):
    return [state[index] ^ round_key[index] for index in range(16)]


def sub_bytes(state):
    return [SBOX[byte_value] for byte_value in state]


def inv_sub_bytes(state):
    return [INV_SBOX[byte_value] for byte_value in state]


def shift_rows(state):
    shifted = [0] * 16
    for row in range(4):
        for column in range(4):
            shifted[row + 4 * column] = state[row + 4 * ((column + row) % 4)]
    return shifted


def inv_shift_rows(state):
    shifted = [0] * 16
    for row in range(4):
        for column in range(4):
            shifted[row + 4 * ((column + row) % 4)] = state[row + 4 * column]
    return shifted


def mix_columns(state):
    mixed = [0] * 16
    for column in range(4):
        column_bytes = state[4 * column:4 * column + 4]
        for row in range(4):
            total = 0
            for index in range(4):
                total ^= gf_multiply(MIX_COLUMNS_MATRIX[row][index], column_bytes[index])
            mixed[row + 4 * column] = total
    return mixed


def inv_mix_columns(state):
    mixed = [0] * 16
    for column in range(4):
        column_bytes = state[4 * column:4 * column + 4]
        for row in range(4):
            total = 0
            for index in range(4):
                total ^= gf_multiply(INV_MIX_COLUMNS_MATRIX[row][index], column_bytes[index])
            mixed[row + 4 * column] = total
    return mixed


def encrypt_block(key_bytes, plaintext_bytes, fault=None):
    """Encrypt one block.  fault=(position, delta) hits the input of round 9."""
    round_keys = expand_key(key_bytes)
    state = add_round_key(list(plaintext_bytes), round_keys[0])
    for round_index in range(1, 10):
        if round_index == 9 and fault is not None:
            fault_position, fault_delta = fault
            state[fault_position] ^= fault_delta
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, round_keys[round_index])
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, round_keys[10])
    return bytes(state)


def encrypt_block_mixcolumns_fault(key_bytes, plaintext_bytes, fault_matrix_element=None):
    round_keys = expand_key(key_bytes)
    state = add_round_key(list(plaintext_bytes), round_keys[0])
    for round_index in range(1, 10):
        state = sub_bytes(state)
        state = shift_rows(state)
        if round_index == 9 and fault_matrix_element is not None:
            fr, fc, fbit = fault_matrix_element
            faulted_matrix = [row[:] for row in MIX_COLUMNS_MATRIX]
            faulted_matrix[fr][fc] ^= (1 << fbit)
            mixed = [0] * 16
            for column in range(4):
                column_bytes = state[4 * column:4 * column + 4]
                for row in range(4):
                    total = 0
                    for index in range(4):
                        total ^= gf_multiply(faulted_matrix[row][index], column_bytes[index])
                    mixed[row + 4 * column] = total
            state = mixed
        else:
            state = mix_columns(state)
        state = add_round_key(state, round_keys[round_index])
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, round_keys[10])
    return bytes(state)


def recover_key_mixcolumns_fault(correct_ct, faulty_cts, fault_info):
    faults_by_row = {}
    for i, (fr, fc, fbit) in enumerate(fault_info):
        if fr not in faults_by_row:
            faults_by_row[fr] = []
        faults_by_row[fr].append((i, fc, fbit))

    rk10 = [None] * 16

    for fr in range(4):
        row_faults = faults_by_row.get(fr, [])
        if len(row_faults) < 3:
            continue

        by_fc = {}
        for idx, fc, fbit in row_faults:
            if fc not in by_fc:
                by_fc[fc] = []
            by_fc[fc].append((idx, fbit))

        fc_faults = None
        for fc, faults in by_fc.items():
            if len(faults) >= 3:
                fc_faults = faults[:3]
                break

        if fc_faults is None:
            continue

        affected_positions = [fr + 4 * ((c - fr) % 4) for c in range(4)]

        for c, p in enumerate(affected_positions):
            all_valid = set(range(256))
            for i in range(3):
                for j in range(i + 1, 3):
                    idx_i, fbit_i = fc_faults[i]
                    idx_j, fbit_j = fc_faults[j]
                    dmi = 1 << fbit_i
                    dmj = 1 << fbit_j

                    valid = set()
                    for k in range(256):
                        correct_byte = correct_ct[p]
                        fi_byte = faulty_cts[idx_i][p]
                        fj_byte = faulty_cts[idx_j][p]

                        correct_sbox_out = correct_byte ^ k
                        fi_sbox_out = fi_byte ^ k
                        fj_sbox_out = fj_byte ^ k

                        correct_sbox_in = INV_SBOX[correct_sbox_out]
                        fi_sbox_in = INV_SBOX[fi_sbox_out]
                        fj_sbox_in = INV_SBOX[fj_sbox_out]

                        delta_i = correct_sbox_in ^ fi_sbox_in
                        delta_j = correct_sbox_in ^ fj_sbox_in

                        if gf_multiply(delta_i, dmj) == gf_multiply(delta_j, dmi):
                            valid.add(k)
                    all_valid &= valid

            if len(all_valid) == 1:
                rk10[p] = next(iter(all_valid))

    return rk10


def invert_last_round(ciphertext_bytes, round_key):
    """Undo the final round, returning the state after round 9's AddRoundKey."""
    without_key = [
        ciphertext_bytes[index] ^ round_key[index] for index in range(16)
    ]
    return inv_sub_bytes(inv_shift_rows(without_key))


def invert_matrix_3x3(matrix):
    """Invert a 3x3 matrix over GF(2^8), or return None when singular."""
    augmented = [
        list(matrix[row]) + [1 if row == column else 0 for column in range(3)]
        for row in range(3)
    ]
    for column in range(3):
        pivot_row = next(
            (row for row in range(column, 3) if augmented[row][column]), None
        )
        if pivot_row is None:
            return None
        augmented[column], augmented[pivot_row] = (
            augmented[pivot_row], augmented[column]
        )
        inverse_pivot = gf_inverse(augmented[column][column])
        augmented[column] = [
            gf_multiply(value, inverse_pivot) for value in augmented[column]
        ]
        for row in range(3):
            if row != column and augmented[row][column]:
                factor = augmented[row][column]
                augmented[row] = [
                    augmented[row][index]
                    ^ gf_multiply(factor, augmented[column][index])
                    for index in range(6)
                ]
    return [row[3:] for row in augmented]


def recover_column_key_bytes(correct_ct, faulty_ct, affected_positions):
    """Recover the four last-round key bytes hit by one fault.

    For the true key, the difference at the input of round 9's MixColumns is a
    single nonzero byte, so InvMixColumns of the four-byte difference has three
    zero components.  Those three linear equations over GF(2^8) leave one free
    variable, so enumerating one difference byte enumerates every consistent
    four-byte key candidate.
    """
    ordered_positions = sorted(affected_positions, key=lambda position: position % 4)
    difference_maps = []
    for position in ordered_positions:
        mapping = {}
        for key_byte in range(256):
            difference_byte = (
                INV_SBOX[correct_ct[position] ^ key_byte]
                ^ INV_SBOX[faulty_ct[position] ^ key_byte]
            )
            mapping.setdefault(difference_byte, []).append(key_byte)
        difference_maps.append(mapping)

    candidate_tuples = set()
    for fault_row in range(4):
        equations = [
            INV_MIX_COLUMNS_MATRIX[row]
            for row in range(4)
            if row != fault_row
        ]
        coefficient_matrix = [
            [equations[row][column] for column in (1, 2, 3)] for row in range(3)
        ]
        free_column = [equations[row][0] for row in range(3)]
        inverse_matrix = invert_matrix_3x3(coefficient_matrix)
        if inverse_matrix is None:
            continue
        for free_value in difference_maps[0]:
            if free_value == 0:
                continue
            right_hand_side = [
                gf_multiply(free_column[row], free_value) for row in range(3)
            ]
            solved = []
            for row in range(3):
                total = 0
                for column in range(3):
                    total ^= gf_multiply(
                        inverse_matrix[row][column], right_hand_side[column]
                    )
                solved.append(total)
            differences = [free_value] + solved
            if not all(
                differences[index] in difference_maps[index]
                for index in range(4)
            ):
                continue
            for first_key in difference_maps[0][free_value]:
                for second_key in difference_maps[1][differences[1]]:
                    for third_key in difference_maps[2][differences[2]]:
                        for fourth_key in difference_maps[3][differences[3]]:
                            candidate_tuples.add(
                                (first_key, second_key, third_key, fourth_key)
                            )
    return ordered_positions, candidate_tuples


def recover_key(correct_ciphertext, faulty_ciphertexts):
    """Recover the last-round key from one correct and several faulty ciphertexts."""
    candidates_by_positions = {}
    for faulty_ciphertext in faulty_ciphertexts:
        differing_positions = [
            index
            for index in range(16)
            if correct_ciphertext[index] != faulty_ciphertext[index]
        ]
        if len(differing_positions) != 4:
            continue
        source_columns = {
            (position // 4 + position % 4) % 4 for position in differing_positions
        }
        if len(source_columns) != 1:
            continue
        ordered_positions, candidates = recover_column_key_bytes(
            correct_ciphertext, faulty_ciphertext, differing_positions
        )
        position_key = tuple(ordered_positions)
        if position_key in candidates_by_positions:
            candidates_by_positions[position_key] &= candidates
        else:
            candidates_by_positions[position_key] = set(candidates)

    last_round_key = [None] * 16
    for positions, candidates in candidates_by_positions.items():
        if len(candidates) != 1:
            continue
        values = next(iter(candidates))
        for position, value in zip(positions, values):
            last_round_key[position] = value
    return last_round_key


def invert_key_schedule(last_round_key):
    """Walk the key schedule backwards to the original 16-byte key."""
    round_keys = [list(last_round_key)]
    for round_index in range(10, 0, -1):
        previous = [0] * 16
        current = round_keys[-1]
        for word_index in range(3, -1, -1):
            if word_index == 0:
                temporary = previous[12:16]
                temporary = temporary[1:] + temporary[:1]
                temporary = [SBOX[byte_value] for byte_value in temporary]
                temporary[0] ^= ROUND_CONSTANTS[round_index - 1]
                for byte_index in range(4):
                    previous[byte_index] = current[byte_index] ^ temporary[byte_index]
            else:
                for byte_index in range(4):
                    previous[4 * word_index + byte_index] = (
                        current[4 * word_index + byte_index]
                        ^ current[4 * (word_index - 1) + byte_index]
                    )
        round_keys.append(previous)
    return bytes(round_keys[-1])


def run_trial(seed):
    """Run one full attack and report whether the key came back exactly."""
    random_generator = random.Random(seed)
    key_bytes = bytes(random_generator.getrandbits(8) for _ in range(16))
    plaintext_bytes = bytes(random_generator.getrandbits(8) for _ in range(16))
    correct_ciphertext = encrypt_block(key_bytes, plaintext_bytes)

    faulty_ciphertexts = []
    # Two faults per round-9 column: the first narrows the key bytes, the
    # second pins them down, because both hit the same ciphertext positions
    # with different fault rows.
    for fault_position in [0, 5, 4, 9, 8, 13, 12, 1]:
        fault_delta = random_generator.randrange(1, 256)
        faulty_ciphertexts.append(
            encrypt_block(key_bytes, plaintext_bytes, (fault_position, fault_delta))
        )

    recovered_last_round_key = recover_key(correct_ciphertext, faulty_ciphertexts)
    if any(byte_value is None for byte_value in recovered_last_round_key):
        return False, len(faulty_ciphertexts)
    recovered_key = invert_key_schedule(recovered_last_round_key)
    return recovered_key == key_bytes, len(faulty_ciphertexts)


def main():
    trial_count = 10
    passed = 0
    faults = 0
    for seed in range(trial_count):
        trial_passed, trial_faults = run_trial(20260603 + seed)
        faults = trial_faults
        passed += 1 if trial_passed else 0
    print(f"FAULTS_PER_ATTACK={faults}")
    print(f"TRIALS={trial_count} PASSED={passed}")
    if passed == trial_count:
        print("PASS: AES-128 key recovered from faulty ciphertexts")
        return 0
    print("FAIL: key recovery failed on at least one trial")
    return 1


if __name__ == "__main__":
    sys.exit(main())
