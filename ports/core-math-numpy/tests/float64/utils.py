from collections.abc import Callable
from typing import TypeVar

import numpy

from core_math_numpy._utils import extract_scalar, mul_add_float64

S_co = TypeVar("S_co", bound=tuple[int, ...], covariant=True)


def samples_float64() -> numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]]:
    MANTISSA_DIGITS = numpy.finfo(numpy.float64).nmant + 1

    xs: list[numpy.float64] = []

    _range_around_float64(numpy.float64(0.0), MANTISSA_DIGITS, xs)
    xs.append(numpy.float64(-0.0))

    for c in [
        numpy.float64(1.0),
        numpy.float64(numpy.e),
        numpy.float64(numpy.pi / 2),
        numpy.float64(numpy.pi),
        numpy.float64(numpy.sqrt(2)),
        numpy.float64(numpy.pi * 2),
    ]:
        _range_around_float64(c, MANTISSA_DIGITS, xs)
        _range_around_float64(-c, MANTISSA_DIGITS, xs)

    xs += [
        numpy.finfo(numpy.float64).eps,
        -numpy.finfo(numpy.float64).eps,
        numpy.float64(numpy.inf),
        numpy.float64(-numpy.inf),
        numpy.finfo(numpy.float64).max,
        numpy.finfo(numpy.float64).min,
        numpy.finfo(numpy.float64).smallest_normal,
        -numpy.finfo(numpy.float64).smallest_normal,
        numpy.float64(numpy.nan),
        numpy.float64(-numpy.nan),
    ]

    return numpy.array(xs)


def _range_around_float64(x: numpy.float64, n: int, out: list[numpy.float64]) -> None:
    spacing_up = numpy.nextafter(x, numpy.float64(numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float64(
                    numpy.array(spacing_up),
                    numpy.array(numpy.float64(i)),
                    numpy.array(x),
                )
            )
        )

    spacing_down = numpy.nextafter(x, numpy.float64(-numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float64(
                    numpy.array(spacing_down),
                    numpy.array(numpy.float64(i)),
                    numpy.array(x),
                )
            )
        )


def check_unary_float64(
    xs: numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ours: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float64]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ],
    reference: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float64]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = reference(xs)

    assert ys1.shape == xs.shape
    assert ys1.dtype == numpy.dtype(numpy.float64)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint64) == ys2.view(numpy.uint64)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float64::{name}({xs[fi]} @ "
        f"{xs.view(numpy.uint64)[fi]:#016x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint64)[fi]:#016x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint64)[fi]:#016x})"
    )


def check_binary_float64(
    xs1: numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    xs2: numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ours: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ],
    reference: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float64]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = reference(xs1, xs2)

    assert ys1.shape == xs1.shape
    assert ys1.dtype == numpy.dtype(numpy.float64)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint64) == ys2.view(numpy.uint64)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float64::{name}({xs1[fi]} @ "
        f"{xs1.view(numpy.uint64)[fi]:#016x}, {xs2[fi]} @ "
        f"{xs2.view(numpy.uint64)[fi]:#016x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint64)[fi]:#016x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint64)[fi]:#016x})"
    )


def _parse_float64(src: str) -> numpy.float64:
    match src:
        case "snan" | "+snan":
            return numpy.uint64(0x7FF4000000000000).view(numpy.float64)
        case "-snan":
            return numpy.uint64(0xFFF4000000000000).view(numpy.float64)
        case "inf" | "+inf":
            return numpy.float64(numpy.inf)
        case "-inf":
            return numpy.float64(-numpy.inf)
        case src:
            return numpy.float64(float.fromhex(src))


def parse_worst_cases_unary_float64(
    src: list[str],
) -> numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]]:
    cases = numpy.loadtxt(src, dtype=numpy.float64, converters=_parse_float64)
    assert cases.ndim == 1
    return cases


def parse_worst_cases_binary_float64(
    src: list[str],
) -> tuple[
    numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]],
    numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]],
]:
    xs1, xs2 = numpy.loadtxt(
        src, dtype=numpy.float64, delimiter=",", converters=_parse_float64, unpack=True
    )
    assert xs1.ndim == 1
    assert xs2.ndim == 1
    assert xs1.size == xs2.size
    return xs1, xs2
