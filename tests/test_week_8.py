"""
Unit tests for the four Week 8 functions:
    encode_coefficient, decode_coefficient, encode_secret, decode_secret

Run with:  pytest -v test_four_functions.py
"""

import pytest

from week_8 import (
    encode_coefficient,
    decode_coefficient,
    encode_secret,
    decode_secret,
    all_valid_secrets,
)


# ===========================================================================
# 1. encode_coefficient
# ===========================================================================

class TestEncodeCoefficient:

    def test_minus_one(self):
        assert encode_coefficient(-1) == "00"

    def test_zero(self):
        assert encode_coefficient(0) == "01"

    def test_one(self):
        assert encode_coefficient(1) == "10"

    def test_result_is_two_bit_string(self):
        for value in (-1, 0, 1):
            bits = encode_coefficient(value)
            assert isinstance(bits, str)
            assert len(bits) == 2
            assert set(bits) <= {"0", "1"}

    def test_unused_code_11_is_never_produced(self):
        assert "11" not in {encode_coefficient(v) for v in (-1, 0, 1)}

    def test_different_values_give_different_codes(self):
        codes = [encode_coefficient(v) for v in (-1, 0, 1)]
        assert len(set(codes)) == 3

    @pytest.mark.parametrize("bad", [2, -2, 3, 100])
    def test_rejects_out_of_range(self, bad):
        with pytest.raises(ValueError):
            encode_coefficient(bad)

    @pytest.mark.parametrize("bad", ["1", "0", None])
    def test_rejects_wrong_type(self, bad):
        with pytest.raises(ValueError):
            encode_coefficient(bad)


# ===========================================================================
# 2. decode_coefficient
# ===========================================================================

class TestDecodeCoefficient:

    def test_00(self):
        assert decode_coefficient("00") == -1

    def test_01(self):
        assert decode_coefficient("01") == 0

    def test_10(self):
        assert decode_coefficient("10") == 1

    def test_unused_code_11_is_rejected(self):
        with pytest.raises(ValueError):
            decode_coefficient("11")

    @pytest.mark.parametrize("bad", ["", "0", "1", "010", "1000"])
    def test_rejects_wrong_length(self, bad):
        with pytest.raises(ValueError):
            decode_coefficient(bad)

    @pytest.mark.parametrize("bad", ["ab", "1a", "-1"])
    def test_rejects_non_binary(self, bad):
        with pytest.raises(ValueError):
            decode_coefficient(bad)

    def test_rejects_int_instead_of_string(self):
        # 10 (int) is not the same as "10" (str)
        with pytest.raises(ValueError):
            decode_coefficient(10)

    @pytest.mark.parametrize("value", [-1, 0, 1])
    def test_inverse_of_encode(self, value):
        assert decode_coefficient(encode_coefficient(value)) == value


# ===========================================================================
# 3. encode_secret
# ===========================================================================

class TestEncodeSecret:

    def test_week5_secret(self):
        # s(x) = 1 - x  ->  (1, -1)  ->  "10" + "00"
        assert encode_secret((1, -1)) == "1000"

    @pytest.mark.parametrize("secret, bits", [
        ((-1, -1), "0000"),
        ((-1, 0), "0001"),
        ((-1, 1), "0010"),
        ((0, -1), "0100"),
        ((0, 0), "0101"),
        ((0, 1), "0110"),
        ((1, -1), "1000"),
        ((1, 0), "1001"),
        ((1, 1), "1010"),
    ])
    def test_full_table_n2(self, secret, bits):
        assert encode_secret(secret) == bits

    def test_s0_is_leftmost(self):
        # order matters: (1, -1) and (-1, 1) must differ
        assert encode_secret((1, -1)) == "1000"
        assert encode_secret((-1, 1)) == "0010"

    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
    def test_length_is_2n(self, n):
        for s in all_valid_secrets(n):
            assert len(encode_secret(s)) == 2 * n

    def test_n1_and_n3(self):
        assert encode_secret((0,)) == "01"
        assert encode_secret((-1, 0, 1)) == "000110"

    def test_accepts_list_as_well_as_tuple(self):
        assert encode_secret([1, -1]) == encode_secret((1, -1))

    def test_empty_secret(self):
        assert encode_secret(()) == ""

    @pytest.mark.parametrize("n", [1, 2, 3, 4])
    def test_no_two_secrets_share_a_code(self, n):
        codes = [encode_secret(s) for s in all_valid_secrets(n)]
        assert len(codes) == len(set(codes))

    @pytest.mark.parametrize("bad", [(1, 2), (5,), (0, -2, 1)])
    def test_rejects_invalid_coefficient(self, bad):
        with pytest.raises(ValueError):
            encode_secret(bad)


# ===========================================================================
# 4. decode_secret
# ===========================================================================

class TestDecodeSecret:

    def test_week5_secret(self):
        assert decode_secret("1000") == (1, -1)

    @pytest.mark.parametrize("bits, secret", [
        ("0000", (-1, -1)),
        ("0101", (0, 0)),
        ("1010", (1, 1)),
        ("0010", (-1, 1)),
        ("0100", (0, -1)),
    ])
    def test_selected_strings(self, bits, secret):
        assert decode_secret(bits) == secret

    def test_returns_tuple(self):
        assert isinstance(decode_secret("1000"), tuple)

    def test_n3(self):
        assert decode_secret("000110") == (-1, 0, 1)

    def test_empty_string(self):
        assert decode_secret("") == ()

    @pytest.mark.parametrize("bad", [
        "0011", "0111", "1011", "1100", "1101", "1110", "1111"
    ])
    def test_rejects_all_seven_invalid_states_n2(self, bad):
        with pytest.raises(ValueError):
            decode_secret(bad)

    @pytest.mark.parametrize("bad", ["1", "100", "10001"])
    def test_rejects_odd_length(self, bad):
        with pytest.raises(ValueError, match="even"):
            decode_secret(bad)

    @pytest.mark.parametrize("bad", ["10a0", "1 00", "1002"])
    def test_rejects_non_binary_characters(self, bad):
        with pytest.raises(ValueError, match="0 or 1"):
            decode_secret(bad)

    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
    def test_exhaustive_roundtrip(self, n):
        """decode(encode(s)) == s for EVERY valid secret (required by the plan)."""
        for s in all_valid_secrets(n):
            assert decode_secret(encode_secret(s)) == s