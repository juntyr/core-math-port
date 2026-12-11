import functools
from typing import Protocol

from array_api.latest import ArrayNamespace, ShapedArray


class Device(Protocol): ...


class DType(Protocol): ...


class uint32(DType, Protocol): ...


class uint64(DType, Protocol): ...


class float16(DType, Protocol): ...


class float32(DType, Protocol): ...


class float64(DType, Protocol): ...


def _frexp_exp_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    # safe cast from integer type to a larger integer type,
    exp = xp.floor(xp.log2(xp.astype(xp.maximum(x, 1), xp.float64)))

    # then lossless truncation of the exponent
    return xp.astype(xp.where(x == 0, 0, exp + 1), xp.uint32)


# https://stackoverflow.com/a/79189999
def count_leading_zeros_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    exp = _frexp_exp_uint32(xp, x)
    return 32 - exp


# https://stackoverflow.com/a/79189999
def count_leading_zeros_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint32]:
    high_exp = _frexp_exp_uint32(xp, xp.astype(x >> 32, xp.uint32))
    low_exp = _frexp_exp_uint32(xp, xp.astype(x & 0xFFFFFFFF, xp.uint32))

    high_exp += 32
    exp = xp.where(high_exp > 32, high_exp, low_exp)

    return 64 - exp


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    x_lowest_bit = x & -x
    exp = _frexp_exp_uint32(xp, xp.astype(x_lowest_bit, xp.float64))
    return xp.where(x == 0, 0, exp - 1)


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint32]:
    x_lowest_bit = x & -x

    high_exp = _frexp_exp_uint32(xp, xp.astype(x_lowest_bit >> 32, xp.uint32))
    low_exp = _frexp_exp_uint32(xp, xp.astype(x_lowest_bit & 0xFFFFFFFF, xp.uint32))

    high_exp += 32
    exp = xp.where(high_exp > 32, high_exp, low_exp)

    return xp.where(x == 0, 0, exp - 1)


def _float16(xp: ArrayNamespace) -> float16:
    return xp.float16  # type: ignore


def _view_float32_as_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float32]
) -> ShapedArray[S, D, uint32]:
    view = xp.view  # type: ignore
    return view(x, xp.uint32)


def _view_uint32_as_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint32]
) -> ShapedArray[S, D, float32]:
    view = xp.view  # type: ignore
    return view(x, xp.float32)


def _view_float64_as_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float64]
) -> ShapedArray[S, D, uint64]:
    view = xp.view  # type: ignore
    return view(x, xp.uint64)


def _view_uint64_as_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint64]
) -> ShapedArray[S, D, float64]:
    view = xp.view  # type: ignore
    return view(x, xp.float64)


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def mul_add_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float16],
    b: ShapedArray[S, D, float16],
    c: ShapedArray[S, D, float16],
) -> ShapedArray[S, D, float16]:
    # exact multiplication without rounding error
    product = xp.astype(a, xp.float32) * xp.astype(b, xp.float32)

    # calculate the sum and its error
    sum, err = _add_with_error_float32(xp, product, xp.astype(c, xp.float32))

    # round the sum to odd
    sum = _round_to_odd_float32(xp, sum, err)

    # final rounding, which gives a correctly-rounded final result
    return xp.astype(sum, _float16(xp))


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def mul_add_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float32],
    b: ShapedArray[S, D, float32],
    c: ShapedArray[S, D, float32],
) -> ShapedArray[S, D, float32]:
    # exact multiplication without rounding error
    product = xp.astype(a, xp.float64) * xp.astype(b, xp.float64)

    # calculate the sum and its error
    sum, err = _add_with_error_float64(xp, product, xp.astype(c, xp.float64))

    # round the sum to odd
    sum = _round_to_odd_float64(xp, sum, err)

    # final rounding, which gives a correctly-rounded final result
    return xp.astype(sum, xp.float32)


# FIXME: https://github.com/data-apis/array-api/issues/591
def _exp2_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float64]
) -> ShapedArray[S, D, float64]:
    exp2 = xp.exp2  # type: ignore
    return exp2(x)


@functools.cache
def _exp2_const_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    e: int,
) -> ShapedArray[tuple[()], D, float64]:
    return _exp2_float64(xp, xp.asarray(e, dtype=xp.float64))


# # https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
# def mul_add_float64(
#     a: Scalar[numpy.float64], b: Scalar[numpy.float64], c: Scalar[numpy.float64]
# ) -> Scalar[numpy.float64]:
#     avoid_subnormal_bias: numpy.float64 = _EXP2_110
#     bias: numpy.float64 = numpy.float64(1.0)
#
#     # calculate the final result as if done normally
#     test_result = numpy.abs(a * b + c)
#     # bias if the result goes too low or too high
#     if (test_result < _EXP2_M500) and (
#         numpy.maximum(numpy.maximum(a, b), c) < _EXP2_800
#     ):
#         bias = avoid_subnormal_bias
#     elif numpy.isinf(test_result):
#         bias = _EXP2_M55
#
#     # calculate using the bias
#     ab, ab_err = _mul_with_error_float64(extract_scalar(a) * bias, extract_scalar(b))
#     abc, abc_err = _add_with_error_float64(ab, extract_scalar(c) * bias)
#
#     # check for infinity or NaN and return early
#     if not numpy.isfinite(abc):
#         # handle the case of "a multiply of two finite values hit infinity even
#         # *with* the bias, but c is the opposite infinity" case and return the
#         # correct result of "c"
#         if numpy.isinf(c) and numpy.isfinite(a) and numpy.isfinite(b):
#             return c
#
#         # otherwise just return the infinity or Nan directly
#         return numpy.array(abc)
#
#     # odd-round the intermediate error result
#     err = _odd_rounded_add_float64(ab_err, abc_err)
#
#     # multiply the smallest-representable normalised value by our avoid-
#     # subnormal bias; any (biased) value below this will go subnormal
#     subnorm_threshold = _EXP2_M1022 * avoid_subnormal_bias
#
#     if (bias == avoid_subnormal_bias) and (numpy.abs(abc) < subnorm_threshold):
#         final_sum, final_sum_err = _add_with_error_float64(abc, err)
#
#         # half of subnorm_threshold; any value between subnorm_threshold and
#         # one_bit_subnormal_threshold will only lose a single bit of precision
#         # when the bias is removed, which requires some extra care
#         one_bit_subnormal_threshold = subnorm_threshold * 0.5
#
#         if numpy.abs(final_sum) >= one_bit_subnormal_threshold:
#             # split into halves
#             rh, rl = _split_float64(final_sum)
#
#             # add the error term into the LOW part of our split value
#             rl = _odd_rounded_add_float64(rl, final_sum_err)
#
#             # divide out the bias from both halves (which will cause rl to
#             # round to its final, correctly-rounded value) then sum them
#             # together (which is perfectly representable)
#             rh /= bias
#             rl /= bias
#
#             return numpy.array(rh + rl)
#         else:
#             # for more-than-one-bit subnormals, we do an odd-rounded addition
#             # of the error term and then divide out the bias, doing full
#             # rounding just once
#             final_sum = _round_to_odd_float64(final_sum, final_sum_err)
#
#             return numpy.array(final_sum / bias)
#     else:
#         # not subnormal, so we can calculate our final result normally and un-
#         # bias the result
#         return numpy.array((abc + err) / bias)


# 2Sum
# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def _add_with_error_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float32],
    b: ShapedArray[S, D, float32],
) -> tuple[ShapedArray[S, D, float32], ShapedArray[S, D, float32]]:
    sum = a + b
    a_ = sum - b
    b_ = sum - a_
    err_a = a - a_
    err_b = b - b_
    err = err_a + err_b
    # Juniper Tyree: -0.0 + -0.0 = -0.0 (+ -0.0)
    err = xp.where((sum == 0) & (err == 0), xp.copysign(err, sum), err)
    return sum, err


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
# https://guillaume.melquiond.fr/doc/08-tc.pdf
def _round_to_odd_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, float32],
    e: ShapedArray[S, D, float32],
) -> ShapedArray[S, D, float32]:
    xu = _view_float32_as_uint32(xp, x)

    # the result is exact
    is_exact = xp.isfinite(x) | (e == 0)
    # the mantissa is already odd
    is_odd = (xu & 1) != 0

    return xp.where(
        is_exact | is_odd,
        x,
        # choose the rounding direction depending on the signs of x and e
        _view_uint32_as_float32(
            xp,
            xp.where(
                (e > 0) ^ (x < 0),
                xu + 1,
                xu - 1,
            ),
        ),
    )


# 2Sum
# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
def _add_with_error_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
    b: ShapedArray[S, D, float64],
) -> tuple[ShapedArray[S, D, float64], ShapedArray[S, D, float64]]:
    sum = a + b
    a_ = sum - b
    b_ = sum - a_
    err_a = a - a_
    err_b = b - b_
    err = err_a + err_b
    # Juniper Tyree: -0.0 + -0.0 = -0.0 (+ -0.0)
    err = xp.where((sum == 0) & (err == 0), xp.copysign(err, sum), err)
    return sum, err


# https://drilian.com/posts/2024.12.31-emulating-the-fmadd-instruction-part-1-32-bit-floats/
# https://guillaume.melquiond.fr/doc/08-tc.pdf
def _round_to_odd_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, float64],
    e: ShapedArray[S, D, float64],
) -> ShapedArray[S, D, float64]:
    xu = _view_float64_as_uint64(xp, x)

    # the result is exact
    is_exact = xp.isfinite(x) | (e == 0)
    # the mantissa is already odd
    is_odd = (xu & 1) != 0

    return xp.where(
        is_exact | is_odd,
        x,
        # choose the rounding direction depending on the signs of x and e
        _view_uint64_as_float64(
            xp,
            xp.where(
                (e > 0) ^ (x < 0),
                xu + 1,
                xu - 1,
            ),
        ),
    )


# Veltkamp's splitting
# https://members.loria.fr/PZimmermann/talks/module3.pdf
# https://members.loria.fr/PZimmermann/papers/split.pdf
def _split_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, float64],
) -> tuple[ShapedArray[S, D, float64], ShapedArray[S, D, float64]]:
    splitter = 134217729  # 2**27 + 1
    gamma = splitter * x
    delta = x - gamma
    x_hi = gamma + delta
    x_lo = x - x_hi
    return x_hi, x_lo


# # 2Mul / 2Prod: Dekker's product
# # https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
# def _mul_with_error_float64(
#     a: numpy.float64, b: numpy.float64
# ) -> tuple[numpy.float64, numpy.float64]:
#     product = a * b
#
#     if not numpy.isfinite(product) or (product == 0.0):
#         # Juniper Tyree: -0.0 * 0.0 = -0.0 (+ -0.0)
#         return product, numpy.copysign(numpy.float64(0.0), product)
#
#     sa = a
#     sb = b
#
#     # scale factors to avoid overflow in split_float64
#     # scaling suggested by Google Search AI mode based on
#     # https://members.loria.fr/PZimmermann/papers/split.pdf
#     if numpy.abs(product) >= _EXP2_M969:
#         if numpy.abs(a) >= _EXP2_996:
#             sa *= _EXP2_M28
#             sb *= _EXP2_28
#         elif numpy.abs(b) >= _EXP2_996:
#             sa *= _EXP2_28
#             sb *= _EXP2_M28
#
#     ah, al = _split_float64(sa)
#     bh, bl = _split_float64(sb)
#
#     # parentheses demonstrate the precise order these operations must occur in
#     err = (((ah * bh - product) + ah * bl) + al * bh) + al * bl
#
#     if product == 0 and err == 0:  # Juniper Tyree: x * -0.0 = -0.0 (+ -0.0)
#         err = numpy.copysign(err, product)
#
#     return product, err


# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def _odd_rounded_add_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
    b: ShapedArray[S, D, float64],
) -> ShapedArray[S, D, float64]:
    sum, err = _add_with_error_float64(xp, a, b)
    return _round_to_odd_float64(xp, sum, err)


def round_ties_away_from_zero_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float32],
) -> ShapedArray[S, D, float32]:
    frac = a % 1
    return xp.round(
        xp.where(frac == 0.5, a, xp.nextafter(a, xp.copysign(xp.inf, frac)))
    )


def round_ties_away_from_zero_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
) -> ShapedArray[S, D, float64]:
    frac = a % 1
    return xp.round(
        xp.where((a % 1) == 0.5, a, xp.nextafter(a, xp.copysign(xp.inf, frac)))
    )


# uint128: TypeAlias = numpy.unsignedinteger
# if not TYPE_CHECKING:
#     uint128 = numpy.dtype([("h", numpy.uint64), ("l", numpy.uint64)], align=True)
#
#
# def uint128_from_high_low(
#     h: Scalar[numpy.uint64], l: Scalar[numpy.uint64]
# ) -> Scalar[uint128]:
#     return numpy.array([h, l]).view(uint128).reshape(())
#
#
# def _uint128_low(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
#     return a["l"]  # type: ignore
#
#
# def _uint128_high(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
#     return a["h"]  # type: ignore
#
#
# def uint128_as_int32(a: Scalar[uint128]) -> Scalar[numpy.int32]:
#     return _uint128_low(a).astype(numpy.int32, casting="unsafe")
#
#
# def uint128_as_uint64(a: Scalar[uint128]) -> Scalar[numpy.uint64]:
#     return _uint128_low(a)
#
#
# def int32_as_uint128(a: Scalar[numpy.int32]) -> Scalar[uint128]:
#     low = a.astype(numpy.uint64, casting="unsafe")
#     high = numpy.int64(-1).view(numpy.uint64) if a < 0 else numpy.uint64(0)
#     return uint128_from_high_low(numpy.array(high), low)
#
#
# def int64_as_uint128(a: Scalar[numpy.int64]) -> Scalar[uint128]:
#     low = a.view(numpy.uint64)
#     high = numpy.int64(-1).view(numpy.uint64) if a < 0 else numpy.uint64(0)
#     return uint128_from_high_low(numpy.array(high), low)
#
#
# def uint128_zero() -> Scalar[uint128]:
#     return uint128_from_high_low(
#         numpy.array(numpy.uint64(0)), numpy.array(numpy.uint64(0))
#     )
#
#
# def uint128_from_uint64(a: Scalar[numpy.uint64]) -> Scalar[uint128]:
#     return uint128_from_high_low(numpy.array(numpy.uint64(0)), a)
#
#
# def uint128_bitwise_and(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     return (
#         (a.flatten().view(numpy.uint64) & b.flatten().view(numpy.uint64))
#         .view(uint128)
#         .reshape(())
#     )
#
#
# def uint128_bitwise_or(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     return (
#         (a.flatten().view(numpy.uint64) | b.flatten().view(numpy.uint64))
#         .view(uint128)
#         .reshape(())
#     )
#
#
# def uint128_bitwise_xor(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     return (
#         (a.flatten().view(numpy.uint64) ^ b.flatten().view(numpy.uint64))
#         .view(uint128)
#         .reshape(())
#     )
#
#
# def uint128_less(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
#     return (_uint128_high(a) < _uint128_high(b)) | (
#         (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) < _uint128_low(b))
#     )
#
#
# def uint128_less_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
#     return (_uint128_high(a) < _uint128_high(b)) | (
#         (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) <= _uint128_low(b))
#     )
#
#
# def uint128_equal(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[numpy.bool]:
#     return (_uint128_high(a) == _uint128_high(b)) & (_uint128_low(a) == _uint128_low(b))
#
#
# # https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
# def uint128_shift_left(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     bhigh, blow = _uint128_high(b), _uint128_low(b)
#     if bhigh > 0:
#         return uint128_zero()
#     shift = blow
#
#     ahigh, alow = _uint128_high(a), _uint128_low(a)
#
#     if shift == 0:
#         return a
#     elif shift < 64:
#         return uint128_from_high_low(
#             (ahigh << shift) | (alow >> (64 - shift)), alow << shift
#         )
#     elif shift == 64:
#         return uint128_from_high_low(alow, numpy.array(numpy.uint64(0)))
#     elif shift < 128:
#         return uint128_from_high_low(alow << (shift - 64), numpy.array(numpy.uint64(0)))
#     else:
#         return uint128_zero()
#
#
# # https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
# def uint128_shift_right(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     bhigh, blow = _uint128_high(b), _uint128_low(b)
#     if bhigh > 0:
#         return uint128_zero()
#     shift = blow
#
#     ahigh, alow = _uint128_high(a), _uint128_low(a)
#
#     if shift == 0:
#         return a
#     elif shift < 64:
#         return uint128_from_high_low(
#             ahigh >> shift, (ahigh << (64 - shift)) | (alow >> shift)
#         )
#     elif shift == 64:
#         return uint128_from_high_low(numpy.array(numpy.uint64(0)), ahigh)
#     elif shift < 128:
#         return uint128_from_high_low(
#             numpy.array(numpy.uint64(0)), ahigh >> (shift - 64)
#         )
#     else:
#         return uint128_zero()
#
#
# # https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
# def uint128_add(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     low = _uint128_low(a) + _uint128_low(b)
#     carry = numpy.uint64(low < _uint128_low(a))
#     high = _uint128_high(a) + _uint128_high(b) + carry
#     return uint128_from_high_low(high, low)
#
#
# # https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
# def uint128_subtract(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     low = _uint128_low(a) - _uint128_low(b)
#     borrow = numpy.uint64(low > _uint128_low(a))
#     high = _uint128_high(a) - _uint128_high(b) - borrow
#     return uint128_from_high_low(high, low)
#
#
# # https://github.com/silk-lang/silk/issues/2470#issue-6068944730
# def _uint64_multiply_wide(
#     a: Scalar[numpy.uint64], b: Scalar[numpy.uint64]
# ) -> Scalar[uint128]:
#     a_low = a & numpy.uint64(0xFFFFFFFF)
#     a_high = a >> numpy.uint64(32)
#     b_low = b & numpy.uint64(0xFFFFFFFF)
#     b_high = b >> numpy.uint64(32)
#
#     low_low = a_low * b_low
#     low_high = a_low * b_high
#     high_low = a_high * b_low
#     high_high = a_high * b_high
#
#     middle = (
#         (low_low >> numpy.uint64(32))
#         + (low_high & numpy.uint64(0xFFFFFFFF))
#         + (high_low & numpy.uint64(0xFFFFFFFF))
#     )
#
#     high = (
#         high_high
#         + (low_high >> numpy.uint64(32))
#         + (high_low >> numpy.uint64(32))
#         + (middle >> numpy.uint64(32))
#     )
#     low = (middle << numpy.uint64(32)) | (low_low & numpy.uint64(0xFFFFFFFF))
#
#     return uint128_from_high_low(numpy.array(high), numpy.array(low))
#
#
# # https://github.com/silk-lang/silk/issues/2470#issue-6068944730
# def uint128_multiply(a: Scalar[uint128], b: Scalar[uint128]) -> Scalar[uint128]:
#     a_low = _uint128_low(a)
#     a_high = _uint128_high(a)
#     b_low = _uint128_low(b)
#     b_high = _uint128_high(b)
#
#     low_low_full = _uint64_multiply_wide(a_low, b_low)
#     low_high_low = a_low * b_high
#     high_low_low = a_high * b_low
#
#     middle_low = _uint128_high(low_low_full) + low_high_low + high_low_low
#
#     low_high = middle_low
#     low_low = _uint128_low(low_low_full)
#
#     return uint128_from_high_low(numpy.array(low_high), low_low)
