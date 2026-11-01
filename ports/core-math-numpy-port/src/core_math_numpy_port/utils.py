import numpy


def count_leading_zeros_uint32(
    x: numpy.uint32,
) -> numpy.uint32:
    """
    https://stackoverflow.com/a/79189999
    """

    # safe cast from integer type to a larger integer type,
    _, exp = numpy.frexp(x.astype(numpy.float64, casting="safe"))

    # then lossless truncation of the number of leading zeros
    return (32 - exp).astype(numpy.uint32, casting="same_value")


def count_leading_zeros_uint64(
    x: numpy.uint64,
) -> numpy.uint32:
    """
    https://stackoverflow.com/a/79189999
    """

    # safe cast from integer type to a larger integer type,
    _, high_exp = numpy.frexp((x >> 32).astype(numpy.float64, casting="same_value"))
    _, low_exp = numpy.frexp(
        (x & numpy.uint64(0xFFFFFFFF)).astype(numpy.float64, casting="same_value")
    )

    # then lossless truncation of the number of leading zeros
    high_exp += 32
    exp = high_exp if high_exp > 32 else low_exp

    return (64 - exp).astype(numpy.uint32, casting="same_value")


def count_trailing_zeros_uint32(
    x: numpy.uint32,
) -> numpy.uint32:
    """
    https://stackoverflow.com/a/79189999
    """

    x_lowest_bit = x & -x

    # safe cast from integer type to a larger integer type,
    _, exp = numpy.frexp(x_lowest_bit.astype(numpy.float64, casting="safe"))

    # then lossless truncation of the number of trailing zeros
    return 0 if x == 0 else (exp - 1).astype(numpy.uint32, casting="same_value")


def count_trailing_zeros_uint64(
    x: numpy.uint64,
) -> numpy.uint32:
    """
    https://stackoverflow.com/a/79189999
    """

    x_lowest_bit = x & -x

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

    return 0 if x == 0 else (exp - 1).astype(numpy.uint32, casting="same_value")


def mul_add_float32(
    a: numpy.float32, b: numpy.float32, c: numpy.float32
) -> numpy.float32:
    raise NotImplementedError("mul_add_float32")


def mul_add_float64(
    a: numpy.float64, b: numpy.float64, c: numpy.float64
) -> numpy.float64:
    raise NotImplementedError("mul_add_float64")
