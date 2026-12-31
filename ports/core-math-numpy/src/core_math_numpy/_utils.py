from typing import TYPE_CHECKING, Final, TypeAlias, TypeVar

import numpy

S_co = TypeVar("S_co", bound=tuple[int, ...], covariant=True)
S_in = TypeVar("S_in", bound=tuple[int, ...])
T_co = TypeVar("T_co", bound=numpy.generic, covariant=True)
T_in = TypeVar("T_in", bound=numpy.generic)


Scalar: TypeAlias = numpy.ndarray[tuple[()], numpy.dtype[T_co]]


# https://stackoverflow.com/a/79189999
def count_leading_zeros_uint32(
    x: Scalar[numpy.uint32],
) -> Scalar[numpy.uint32]:
    # safe cast from integer type to a larger integer type,
    _, exp = numpy.frexp(x.astype(numpy.float64, casting="safe"))

    # then lossless truncation of the number of leading zeros
    return numpy.array(32 - exp).astype(numpy.uint32, casting="same_value")


# https://stackoverflow.com/a/79189999
def count_leading_zeros_uint64(
    x: Scalar[numpy.uint64],
) -> Scalar[numpy.uint32]:
    # safe cast from integer type to a larger integer type,
    _, high_exp = numpy.frexp((x >> 32).astype(numpy.float64, casting="same_value"))
    _, low_exp = numpy.frexp(
        (x & numpy.uint64(0xFFFFFFFF)).astype(numpy.float64, casting="same_value")
    )

    # then lossless truncation of the number of leading zeros
    high_exp += 32
    exp = high_exp if high_exp > 32 else low_exp

    return numpy.array(64 - exp).astype(numpy.uint32, casting="same_value")


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint32(
    x: Scalar[numpy.uint32],
) -> Scalar[numpy.uint32]:
    x_lowest_bit: Scalar[numpy.uint32] = x & -x

    # safe cast from integer type to a larger integer type,
    _, exp = numpy.frexp(x_lowest_bit.astype(numpy.float64, casting="safe"))

    # then lossless truncation of the number of trailing zeros
    return (
        numpy.array(numpy.uint32(0))
        if x == 0
        else numpy.array(exp - 1).astype(numpy.uint32, casting="same_value")
    )


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint64(
    x: Scalar[numpy.uint64],
) -> Scalar[numpy.uint32]:
    x_lowest_bit: Scalar[numpy.uint64] = x & -x

    # safe cast from integer type to a larger integer type,
    _, high_exp = numpy.frexp(
        (x_lowest_bit >> 32).astype(numpy.float64, casting="same_value")
    )
    _, low_exp = numpy.frexp(
        (x_lowest_bit & numpy.uint64(0xFFFFFFFF)).astype(
            numpy.float64, casting="same_value"
        )
    )

    # then lossless truncation of the number of leading zeros
    high_exp += 32
    exp = high_exp if high_exp > 32 else low_exp

    return (
        numpy.array(numpy.uint32(0))
        if x == 0
        else numpy.array(exp - 1).astype(numpy.uint32, casting="same_value")
    )


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def mul_add_float16(
    a: Scalar[numpy.float16], b: Scalar[numpy.float16], c: Scalar[numpy.float16]
) -> Scalar[numpy.float16]:
    # exact multiplication without rounding error
    product = numpy.float32(a) * numpy.float32(b)

    # calculate the sum and its error
    sum, err = _add_with_error_float32(product, numpy.float32(c))

    # round the sum to odd
    sum = _round_to_odd_float32(sum, err)

    # final rounding, which gives a correctly-rounded final result
    return numpy.array(sum).astype(numpy.float16, casting="unsafe")


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def mul_add_float32(
    a: Scalar[numpy.float32], b: Scalar[numpy.float32], c: Scalar[numpy.float32]
) -> Scalar[numpy.float32]:
    # exact multiplication without rounding error
    product = numpy.float64(a) * numpy.float64(b)

    # calculate the sum and its error
    sum, err = _add_with_error_float64(product, numpy.float64(c))

    # round the sum to odd
    sum = _round_to_odd_float64(sum, err)

    # final rounding, which gives a correctly-rounded final result
    return numpy.array(sum).astype(numpy.float32, casting="unsafe")


_EXP2_M1022: Final[numpy.float64] = numpy.exp2(numpy.float64(-1022))
_EXP2_M969: Final[numpy.float64] = numpy.exp2(numpy.float64(-969))
_EXP2_M500: Final[numpy.float64] = numpy.exp2(numpy.float64(-500))
_EXP2_M55: Final[numpy.float64] = numpy.exp2(numpy.float64(-55))
_EXP2_M28: Final[numpy.float64] = numpy.exp2(numpy.float64(-28))
_EXP2_28: Final[numpy.float64] = numpy.exp2(numpy.float64(28))
_EXP2_110: Final[numpy.float64] = numpy.exp2(numpy.float64(110))
_EXP2_800: Final[numpy.float64] = numpy.exp2(numpy.float64(800))
_EXP2_996: Final[numpy.float64] = numpy.exp2(numpy.float64(996))


# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def mul_add_float64(
    a: Scalar[numpy.float64], b: Scalar[numpy.float64], c: Scalar[numpy.float64]
) -> Scalar[numpy.float64]:
    avoid_subnormal_bias: numpy.float64 = _EXP2_110
    bias: numpy.float64 = numpy.float64(1.0)

    # calculate the final result as if done normally
    test_result = numpy.abs(a * b + c)
    # bias if the result goes too low or too high
    if (test_result < _EXP2_M500) and (
        numpy.maximum(numpy.maximum(a, b), c) < _EXP2_800
    ):
        bias = avoid_subnormal_bias
    elif numpy.isinf(test_result):
        bias = _EXP2_M55

    # calculate using the bias
    ab, ab_err = _mul_with_error_float64(extract_scalar(a) * bias, extract_scalar(b))
    abc, abc_err = _add_with_error_float64(ab, extract_scalar(c) * bias)

    # check for infinity or NaN and return early
    if not numpy.isfinite(abc):
        # handle the case of "a multiply of two finite values hit infinity even
        # *with* the bias, but c is the opposite infinity" case and return the
        # correct result of "c"
        if numpy.isinf(c) and numpy.isfinite(a) and numpy.isfinite(b):
            return c

        # otherwise just return the infinity or Nan directly
        return numpy.array(abc)

    # odd-round the intermediate error result
    err = _odd_rounded_add_float64(ab_err, abc_err)

    # multiply the smallest-representable normalised value by our avoid-
    # subnormal bias; any (biased) value below this will go subnormal
    subnorm_threshold = _EXP2_M1022 * avoid_subnormal_bias

    if (bias == avoid_subnormal_bias) and (numpy.abs(abc) < subnorm_threshold):
        final_sum, final_sum_err = _add_with_error_float64(abc, err)

        # half of subnorm_threshold; any value between subnorm_threshold and
        # one_bit_subnormal_threshold will only lose a single bit of precision
        # when the bias is removed, which requires some extra care
        one_bit_subnormal_threshold = subnorm_threshold * 0.5

        if numpy.abs(final_sum) >= one_bit_subnormal_threshold:
            # split into halves
            rh, rl = _split_float64(final_sum)

            # add the error term into the LOW part of our split value
            rl = _odd_rounded_add_float64(rl, final_sum_err)

            # divide out the bias from both halves (which will cause rl to
            # round to its final, correctly-rounded value) then sum them
            # together (which is perfectly representable)
            rh /= bias
            rl /= bias

            return numpy.array(rh + rl)
        else:
            # for more-than-one-bit subnormals, we do an odd-rounded addition
            # of the error term and then divide out the bias, doing full
            # rounding just once
            final_sum = _round_to_odd_float64(final_sum, final_sum_err)

            return numpy.array(final_sum / bias)
    else:
        # not subnormal, so we can calculate our final result normally and un-
        # bias the result
        return numpy.array((abc + err) / bias)


# 2Sum
# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def _add_with_error_float32(
    a: numpy.float32, b: numpy.float32
) -> tuple[numpy.float32, numpy.float32]:
    sum = a + b
    a_ = sum - b
    b_ = sum - a_
    err_a = a - a_
    err_b = b - b_
    err = err_a + err_b
    if sum == 0 and err == 0:  # Juniper Tyree: -0.0 + -0.0 = -0.0 (+ -0.0)
        err = numpy.copysign(err, sum)
    return sum, err


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
# https://guillaume.melquiond.fr/doc/08-tc.pdf
def _round_to_odd_float32(x: numpy.float32, e: numpy.float32) -> numpy.float32:
    if not numpy.isfinite(x) or (e == 0):
        # the result is exact
        return x

    xu = x.view(numpy.uint32)

    if (xu & 1) != 0:
        # the mantissa is already odd
        return x

    # choose the rounding direction depending on the signs of x and e
    if (e > 0) ^ (x < 0):
        return (xu + 1).view(numpy.float32)
    else:
        return (xu - 1).view(numpy.float32)


# 2Sum
# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def _add_with_error_float64(
    a: numpy.float64, b: numpy.float64
) -> tuple[numpy.float64, numpy.float64]:
    sum = a + b
    a_ = sum - b
    b_ = sum - a_
    err_a = a - a_
    err_b = b - b_
    err = err_a + err_b
    if sum == 0 and err == 0:  # Juniper Tyree: -0.0 + -0.0 = -0.0 (+ -0.0)
        err = numpy.copysign(err, sum)
    return sum, err


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
# https://guillaume.melquiond.fr/doc/08-tc.pdf
def _round_to_odd_float64(x: numpy.float64, e: numpy.float64) -> numpy.float64:
    if not numpy.isfinite(x) or (e == 0):
        # the result is exact
        return x

    xu = x.view(numpy.uint64)

    if (xu & 1) != 0:
        # the mantissa is already odd
        return x

    # choose the rounding direction depending on the signs of x and e
    if (e > 0) ^ (x < 0):
        return (xu + 1).view(numpy.float64)
    else:
        return (xu - 1).view(numpy.float64)


# Veltkamp's splitting
# https://members.loria.fr/PZimmermann/talks/module3.pdf
# https://members.loria.fr/PZimmermann/papers/split.pdf
def _split_float64(x: numpy.float64) -> tuple[numpy.float64, numpy.float64]:
    splitter = numpy.float64(134217729)  # 2**27 + 1
    gamma = splitter * x
    delta = x - gamma
    x_hi = gamma + delta
    x_lo = x - x_hi
    return x_hi, x_lo


# 2Mul / 2Prod: Dekker's product
# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def _mul_with_error_float64(
    a: numpy.float64, b: numpy.float64
) -> tuple[numpy.float64, numpy.float64]:
    product = a * b

    if not numpy.isfinite(product) or (product == 0.0):
        # Juniper Tyree: -0.0 * 0.0 = -0.0 (+ -0.0)
        return product, numpy.copysign(numpy.float64(0.0), product)

    sa = a
    sb = b

    # scale factors to avoid overflow in split_float64
    # scaling suggested by Google Search AI mode based on
    # https://members.loria.fr/PZimmermann/papers/split.pdf
    if numpy.abs(product) >= _EXP2_M969:
        if numpy.abs(a) >= _EXP2_996:
            sa *= _EXP2_M28
            sb *= _EXP2_28
        elif numpy.abs(b) >= _EXP2_996:
            sa *= _EXP2_28
            sb *= _EXP2_M28

    ah, al = _split_float64(sa)
    bh, bl = _split_float64(sb)

    # parentheses demonstrate the precise order these operations must occur in
    err = (((ah * bh - product) + ah * bl) + al * bh) + al * bl

    if product == 0 and err == 0:  # Juniper Tyree: x * -0.0 = -0.0 (+ -0.0)
        err = numpy.copysign(err, product)

    return product, err


# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def _odd_rounded_add_float64(a: numpy.float64, b: numpy.float64) -> numpy.float64:
    sum, err = _add_with_error_float64(a, b)
    return _round_to_odd_float64(sum, err)


def extract_scalar(a: Scalar[T_co]) -> T_co:
    return a[()]  # type: ignore


def round_ties_away_from_zero_float32(
    a: Scalar[numpy.float32],
) -> Scalar[numpy.float32]:
    frac, _int = numpy.modf(a)
    return numpy.rint(
        numpy.nextafter(a, numpy.copysign(numpy.inf, a)) if frac == 0.5 else a
    )


def round_ties_away_from_zero_float64(
    a: Scalar[numpy.float64],
) -> Scalar[numpy.float64]:
    frac, _int = numpy.modf(a)
    return numpy.rint(
        numpy.nextafter(a, numpy.copysign(numpy.inf, a)) if frac == 0.5 else a
    )


uint128: TypeAlias = numpy.unsignedinteger  # noqa: PYI042
if not TYPE_CHECKING:
    uint128 = numpy.dtype([("h", numpy.uint64), ("l", numpy.uint64)], align=True)


def uint128_from_high_low(
    h: Scalar[numpy.uint64], l: Scalar[numpy.uint64]
) -> Scalar[uint128]:
    return numpy.array([h, l]).view(uint128).reshape(())


def _uint128_low(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
    return a["l"]  # type: ignore


def _uint128_high(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
    return a["h"]  # type: ignore


def uint128_as_int32(a: Scalar[uint128]) -> Scalar[numpy.int32]:
    return _uint128_low(a).astype(numpy.int32, casting="unsafe")


def uint128_as_uint64(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
    return _uint128_low(a)


def int32_as_uint128(a: Scalar[numpy.int32]) -> Scalar[uint128]:
    low = a.astype(numpy.uint64, casting="unsafe")
    high = numpy.int64(-1).view(numpy.uint64) if a < 0 else numpy.uint64(0)
    return uint128_from_high_low(numpy.array(high), low)


def int64_as_uint128(a: Scalar[numpy.int64]) -> Scalar[uint128]:
    low = a.view(numpy.uint64)
    high = numpy.int64(-1).view(numpy.uint64) if a < 0 else numpy.uint64(0)
    return uint128_from_high_low(numpy.array(high), low)


def uint128_zero() -> Scalar[uint128]:
    return uint128_from_high_low(
        numpy.array(numpy.uint64(0)), numpy.array(numpy.uint64(0))
    )


def uint128_from_uint64(a: Scalar[numpy.uint64]) -> Scalar[uint128]:
    return uint128_from_high_low(numpy.array(numpy.uint64(0)), a)


def uint128_bitwise_and(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    return (
        (a.flatten().view(numpy.uint64) & b.flatten().view(numpy.uint64))
        .view(uint128)
        .reshape(())
    )


def uint128_bitwise_or(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    return (
        (a.flatten().view(numpy.uint64) | b.flatten().view(numpy.uint64))
        .view(uint128)
        .reshape(())
    )


def uint128_bitwise_xor(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    return (
        (a.flatten().view(numpy.uint64) ^ b.flatten().view(numpy.uint64))
        .view(uint128)
        .reshape(())
    )


def uint128_greater(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) > _uint128_high(b)) | (
        (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) > _uint128_low(b))
    )


def uint128_greater_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) > _uint128_high(b)) | (
        (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) >= _uint128_low(b))
    )


def uint128_less(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) < _uint128_high(b)) | (
        (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) < _uint128_low(b))
    )


def uint128_less_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) < _uint128_high(b)) | (
        (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) <= _uint128_low(b))
    )


def uint128_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) == _uint128_low(b))


def uint128_not_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
    return (_uint128_high(a) != _uint128_high(b)) | (_uint128_low(a) != _uint128_low(b))


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_shift_left(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    bhigh, blow = _uint128_high(b), _uint128_low(b)
    if bhigh > 0:
        return uint128_zero()
    shift = blow

    ahigh, alow = _uint128_high(a), _uint128_low(a)

    if shift == 0:
        return a
    elif shift < 64:
        return uint128_from_high_low(
            (ahigh << shift) | (alow >> (64 - shift)), alow << shift
        )
    elif shift == 64:
        return uint128_from_high_low(alow, numpy.array(numpy.uint64(0)))
    elif shift < 128:
        return uint128_from_high_low(alow << (shift - 64), numpy.array(numpy.uint64(0)))
    else:
        return uint128_zero()


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_shift_right(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    bhigh, blow = _uint128_high(b), _uint128_low(b)
    if bhigh > 0:
        return uint128_zero()
    shift = blow

    ahigh, alow = _uint128_high(a), _uint128_low(a)

    if shift == 0:
        return a
    elif shift < 64:
        return uint128_from_high_low(
            ahigh >> shift, (ahigh << (64 - shift)) | (alow >> shift)
        )
    elif shift == 64:
        return uint128_from_high_low(numpy.array(numpy.uint64(0)), ahigh)
    elif shift < 128:
        return uint128_from_high_low(
            numpy.array(numpy.uint64(0)), ahigh >> (shift - 64)
        )
    else:
        return uint128_zero()


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_add(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    low = _uint128_low(a) + _uint128_low(b)
    carry = numpy.uint64(low < _uint128_low(a))
    high = _uint128_high(a) + _uint128_high(b) + carry
    return uint128_from_high_low(high, low)


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_subtract(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    low = _uint128_low(a) - _uint128_low(b)
    borrow = numpy.uint64(low > _uint128_low(a))
    high = _uint128_high(a) - _uint128_high(b) - borrow
    return uint128_from_high_low(high, low)


# https://github.com/silk-lang/silk/issues/2470#issue-6068944730
def _uint64_multiply_wide(
    a: Scalar[numpy.uint64], b: Scalar[numpy.uint64]
) -> Scalar[uint128]:
    a_low = a & numpy.uint64(0xFFFFFFFF)
    a_high = a >> numpy.uint64(32)
    b_low = b & numpy.uint64(0xFFFFFFFF)
    b_high = b >> numpy.uint64(32)

    low_low = a_low * b_low
    low_high = a_low * b_high
    high_low = a_high * b_low
    high_high = a_high * b_high

    middle = (
        (low_low >> numpy.uint64(32))
        + (low_high & numpy.uint64(0xFFFFFFFF))
        + (high_low & numpy.uint64(0xFFFFFFFF))
    )

    high = (
        high_high
        + (low_high >> numpy.uint64(32))
        + (high_low >> numpy.uint64(32))
        + (middle >> numpy.uint64(32))
    )
    low = (middle << numpy.uint64(32)) | (low_low & numpy.uint64(0xFFFFFFFF))

    return uint128_from_high_low(numpy.array(high), numpy.array(low))


# https://github.com/silk-lang/silk/issues/2470#issue-6068944730
def uint128_multiply(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
    a_low = _uint128_low(a)
    a_high = _uint128_high(a)
    b_low = _uint128_low(b)
    b_high = _uint128_high(b)

    low_low_full = _uint64_multiply_wide(a_low, b_low)
    low_high_low = a_low * b_high
    high_low_low = a_high * b_low

    middle_low = _uint128_high(low_low_full) + low_high_low + high_low_low

    low_high = middle_low
    low_low = _uint128_low(low_low_full)

    return uint128_from_high_low(numpy.array(low_high), low_low)


def stack_into(
    arrays: list[numpy.ndarray[S_co, numpy.dtype[T_in]]]
    | tuple[numpy.ndarray[S_co, numpy.dtype[T_in]], ...]
    | list[T_in]
    | tuple[T_in, ...],
    shape: S_in,
    dtype: type[T_in],
) -> numpy.ndarray[S_in, numpy.dtype[T_in]]:
    return numpy.stack(arrays, out=numpy.empty(shape, dtype=dtype))  # type: ignore[arg-type]
