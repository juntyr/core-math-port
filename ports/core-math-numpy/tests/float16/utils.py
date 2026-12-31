from collections.abc import Callable
from typing import TypeVar

import numpy

from core_math_numpy._utils import extract_scalar, mul_add_float16

S_co = TypeVar("S_co", bound=tuple[int, ...], covariant=True)


def samples_float16() -> numpy.ndarray[tuple[int], numpy.dtype[numpy.float16]]:
    MANTISSA_DIGITS = numpy.finfo(numpy.float16).nmant + 1

    xs: list[numpy.float16] = []

    _range_around_float16(numpy.float16(0.0), MANTISSA_DIGITS, xs)
    xs.append(numpy.float16(-0.0))

    for c in [
        numpy.float16(1.0),
        numpy.float16(numpy.e),
        numpy.float16(numpy.pi / 2),
        numpy.float16(numpy.pi),
        numpy.float16(numpy.sqrt(2)),
        numpy.float16(numpy.pi * 2),
    ]:
        _range_around_float16(c, MANTISSA_DIGITS, xs)
        _range_around_float16(-c, MANTISSA_DIGITS, xs)

    xs += [
        numpy.finfo(numpy.float16).eps,
        -numpy.finfo(numpy.float16).eps,
        numpy.float16(numpy.inf),
        numpy.float16(-numpy.inf),
        numpy.finfo(numpy.float16).max,
        numpy.finfo(numpy.float16).min,
        numpy.finfo(numpy.float16).smallest_normal,
        -numpy.finfo(numpy.float16).smallest_normal,
        numpy.float16(numpy.nan),
        numpy.float16(-numpy.nan),
    ]

    return numpy.array(xs)


def _range_around_float16(x: numpy.float16, n: int, out: list[numpy.float16]) -> None:
    spacing_up = numpy.nextafter(x, numpy.float16(numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float16(
                    numpy.array(spacing_up),
                    numpy.array(numpy.float16(i)),
                    numpy.array(x),
                )
            )
        )

    spacing_down = numpy.nextafter(x, numpy.float16(-numpy.inf)) - x
    for i in range(n):
        out.append(
            extract_scalar(
                mul_add_float16(
                    numpy.array(spacing_down),
                    numpy.array(numpy.float16(i)),
                    numpy.array(x),
                )
            )
        )


def check_unary_float16(
    xs: numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ours: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ],
    reference: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = reference(xs)

    assert ys1.shape == xs.shape
    assert ys1.dtype == numpy.dtype(numpy.float16)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint16) == ys2.view(numpy.uint16)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float16::{name}({xs[fi]} @ "
        f"{xs.view(numpy.uint16)[fi]:#04x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint16)[fi]:#04x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint16)[fi]:#04x})"
    )


def check_unary_binary_float16(
    xs: numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ours: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
        ],
    ],
    reference: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
        ],
    ],
    name: str,
) -> None:
    ys11, ys12 = ours(xs)
    ys21, ys22 = reference(xs)

    assert ys11.shape == xs.shape
    assert ys11.dtype == numpy.dtype(numpy.float16)
    assert ys12.shape == xs.shape
    assert ys12.dtype == numpy.dtype(numpy.float16)
    assert ys11.shape == ys21.shape
    assert ys11.dtype == ys21.dtype
    assert ys12.shape == ys22.shape
    assert ys12.dtype == ys22.dtype

    i1 = (ys11.view(numpy.uint16) == ys21.view(numpy.uint16)) | (
        numpy.isnan(ys11) & numpy.isnan(ys21)
    )
    fi1 = numpy.argmax(~i1)

    assert numpy.all(i1), (
        f"{numpy.mean(~i1):.2%}: float16::{name}({xs[fi1]} @ "
        f"{xs.view(numpy.uint16)[fi1]:#04x})[0] = ({ys11[fi1]} @ "
        f"{ys11.view(numpy.uint16)[fi1]:#04x}) vs ({ys21[fi1]} @ "
        f"{ys21.view(numpy.uint16)[fi1]:#04x})"
    )

    i2 = (ys12.view(numpy.uint16) == ys22.view(numpy.uint16)) | (
        numpy.isnan(ys12) & numpy.isnan(ys22)
    )
    fi2 = numpy.argmax(~i2)

    assert numpy.all(i2), (
        f"{numpy.mean(~i2):.2%}: float16::{name}({xs[fi2]} @ "
        f"{xs.view(numpy.uint16)[fi2]:#04x})[1] = ({ys12[fi2]} @ "
        f"{ys12.view(numpy.uint16)[fi2]:#04x}) vs ({ys22[fi2]} @ "
        f"{ys22.view(numpy.uint16)[fi2]:#04x})"
    )


def check_unary_binary_float16_int32(
    xs: numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ours: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.int32]],
        ],
    ],
    reference: Callable[
        [numpy.ndarray[S_co, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.int32]],
        ],
    ],
    name: str,
) -> None:
    ys11, ys12 = ours(xs)
    ys21, ys22 = reference(xs)

    assert ys11.shape == xs.shape
    assert ys11.dtype == numpy.dtype(numpy.float16)
    assert ys12.shape == xs.shape
    assert ys12.dtype == numpy.dtype(numpy.int32)
    assert ys11.shape == ys21.shape
    assert ys11.dtype == ys21.dtype
    assert ys12.shape == ys22.shape
    assert ys12.dtype == ys22.dtype

    i1 = (ys11.view(numpy.uint16) == ys21.view(numpy.uint16)) | (
        numpy.isnan(ys11) & numpy.isnan(ys21)
    )
    fi1 = numpy.argmax(~i1)

    assert numpy.all(i1), (
        f"{numpy.mean(~i1):.2%}: float16::{name}({xs[fi1]} @ "
        f"{xs.view(numpy.uint16)[fi1]:#04x})[0] = ({ys11[fi1]} @ "
        f"{ys11.view(numpy.uint16)[fi1]:#04x}) vs ({ys21[fi1]} @ "
        f"{ys21.view(numpy.uint16)[fi1]:#04x})"
    )

    i2 = ys12 == ys22
    fi2 = numpy.argmax(~i2)

    assert numpy.all(i2), (
        f"{numpy.mean(~i2):.2%}: float16::{name}({xs[fi2]} @ "
        f"{xs.view(numpy.uint16)[fi2]:#04x})[1] = {ys12[fi2]} vs {ys22[fi2]}"
    )


def check_binary_float16(
    xs1: numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    xs2: numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ours: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ],
    reference: Callable[
        [
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
            numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
        ],
        numpy.ndarray[S_co, numpy.dtype[numpy.float16]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = reference(xs1, xs2)

    assert ys1.shape == xs1.shape
    assert ys1.dtype == numpy.dtype(numpy.float16)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (ys1.view(numpy.uint16) == ys2.view(numpy.uint16)) | (
        numpy.isnan(ys1) & numpy.isnan(ys2)
    )
    fi = numpy.argmax(~i)

    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%}: float16::{name}({xs1[fi]} @ "
        f"{xs1.view(numpy.uint16)[fi]:#04x}, {xs2[fi]} @ "
        f"{xs2.view(numpy.uint16)[fi]:#04x}) = ({ys1[fi]} @ "
        f"{ys1.view(numpy.uint16)[fi]:#04x}) vs ({ys2[fi]} @ "
        f"{ys2.view(numpy.uint16)[fi]:#04x})"
    )
