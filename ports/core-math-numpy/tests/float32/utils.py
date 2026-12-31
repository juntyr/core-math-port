from collections.abc import Callable
from typing import TypeVar

import numpy

from core_math_numpy._utils import extract_scalar, mul_add_float32

S_co = TypeVar("S_co", bound=tuple[int, ...], covariant=True)


def samples_float32() -> numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]:
    MANTISSA_DIGITS = numpy.finfo(numpy.float32).nmant + 1

    xs: list[numpy.float32] = []

    _range_around_float32(numpy.float32(0.0), MANTISSA_DIGITS, xs)
    xs.append(numpy.float32(-0.0))

    for c in [
        numpy.float32(1.0),
        numpy.float32(numpy.e),
        numpy.float32(numpy.pi / 2),
        numpy.float32(numpy.pi),
        numpy.float32(numpy.sqrt(2)),
        numpy.float32(numpy.pi * 2),
    ]:
        _range_around_float32(c, MANTISSA_DIGITS, xs)
        _range_around_float32(-c, MANTISSA_DIGITS, xs)

    xs += [
        numpy.finfo(numpy.float32).eps,
        -numpy.finfo(numpy.float32).eps,
        numpy.float32(numpy.inf),
        numpy.float32(-numpy.inf),
        numpy.finfo(numpy.float32).max,
        numpy.finfo(numpy.float32).min,
        numpy.finfo(numpy.float32).smallest_normal,
        -numpy.finfo(numpy.float32).smallest_normal,
        numpy.float32(numpy.nan),
        numpy.float32(-numpy.nan),
    ]

    return numpy.array(xs)


def _range_around_float32(x: numpy.float32, n: int, out: list[numpy.float32]) -> None:
    spacing_up = numpy.nextafter(x, numpy.float32(numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float32(
                    numpy.array(spacing_up),
                    numpy.array(numpy.float32(i)),
                    numpy.array(x),
                )
            )
        )

    spacing_down = numpy.nextafter(x, numpy.float32(-numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float32(
                    numpy.array(spacing_down),
                    numpy.array(numpy.float32(i)),
                    numpy.array(x),
                )
            )
        )


def check_unary_float32(
    xs: numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ours: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float32]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ],
    reference: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float32]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = reference(xs)

    assert ys1.shape == xs.shape
    assert ys1.dtype == numpy.dtype(numpy.float32)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint32) == ys2.view(numpy.uint32)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float32::{name}({xs[fi]} @ "
        f"{xs.view(numpy.uint32)[fi]:#08x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint32)[fi]:#08x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint32)[fi]:#08x})"
    )


def check_binary_float32(
    xs1: numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    xs2: numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ours: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ],
    reference: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float32]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = reference(xs1, xs2)

    assert ys1.shape == xs1.shape
    assert ys1.dtype == numpy.dtype(numpy.float32)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint32) == ys2.view(numpy.uint32)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float32::{name}({xs1[fi]} @ "
        f"{xs1.view(numpy.uint32)[fi]:#08x}, {xs2[fi]} @ "
        f"{xs2.view(numpy.uint32)[fi]:#08x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint32)[fi]:#08x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint32)[fi]:#08x})"
    )


def _parse_float32(src: str) -> numpy.float32:
    match src:
        case "snan" | "+snan":
            return numpy.uint32(0x7F800001).view(numpy.float32)
        case "-snan":
            return numpy.uint32(0xFF800001).view(numpy.float32)
        case "inf" | "+inf":
            return numpy.float32(numpy.inf)
        case "-inf":
            return numpy.float32(-numpy.inf)
        case src:
            return numpy.float32(float.fromhex(src.removesuffix("f")))


def parse_worst_cases_binary_float32(
    src: list[str],
) -> tuple[
    numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]],
    numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]],
]:
    xs1, xs2 = numpy.loadtxt(
        src, dtype=numpy.float32, delimiter=",", converters=_parse_float32, unpack=True
    )
    assert xs1.ndim == 1
    assert xs2.ndim == 1
    assert xs1.size == xs2.size
    return xs1, xs2
