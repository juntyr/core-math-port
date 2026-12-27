from collections.abc import Callable
from typing import Final, Literal, assert_never

import numpy
from array_api.latest import ArrayNamespace
from array_api_compat import array_namespace

from core_math_array_api.utils import (
    Device,
    DType,
    ShapedArray,
    _view_float64_as_uint64,
    float64,
    mul_add_float64,
)

type Backend = Literal["strict", "numpy"]
BACKENDS: Final[tuple[Backend, ...]] = ("strict", "numpy")


def get_xp(backend: Backend) -> ArrayNamespace[ShapedArray, DType, Device]:
    match backend:
        case "strict":
            xp = _setup_array_api_strict()
            return array_namespace(xp.zeros(()))  # type: ignore
        case "numpy":
            return array_namespace(numpy.zeros(()))  # type: ignore
        case _:
            assert_never(backend)
            raise ValueError(f"unsupported {backend} backend")


def _setup_array_api_strict():
    import array_api_strict as xp_

    if getattr(xp_, "_patched", False):
        return xp_

    def view(self, /, dtype):
        return self.__class__._new(
            self._array.view(dtype._np_dtype), device=self.device
        )

    xp_._array_object.Array.view = view

    def exp2(x):
        return x.__class__._new(numpy.exp2(x._array), device=x.device)

    xp_.exp2 = exp2

    def frexp(x):
        return tuple(
            x.__class__._new(y, device=x.device) for y in numpy.frexp(x._array)
        )

    xp_.frexp = frexp

    def ldexp(x1, x2):
        return x1.__class__._new(numpy.ldexp(x1._array, x2._array), device=x1.device)

    xp_.ldexp = ldexp

    xp_.patched = True

    return xp_


def _float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: float | ShapedArray[tuple[()], D, float64],
) -> ShapedArray[tuple[()], D, float64]:
    return xp.asarray(x, dtype=xp.float64)


def samples_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
) -> ShapedArray[tuple[int], D, float64]:
    MANTISSA_DIGITS = 53  # xp.finfo(xp.float64).nmant + 1

    xs: list[ShapedArray[tuple[()], D, float64]] = []

    _range_around_float64(xp, _float64(xp, 0.0), MANTISSA_DIGITS, xs)
    xs.append(_float64(xp, -0.0))

    for c in [
        _float64(xp, 1.0),
        _float64(xp, xp.e),
        _float64(xp, xp.pi / 2),
        _float64(xp, xp.pi),
        _float64(xp, xp.sqrt(xp.asarray(2, dtype=xp.float64))),
        _float64(xp, xp.pi * 2),
    ]:
        _range_around_float64(xp, c, MANTISSA_DIGITS, xs)
        _range_around_float64(xp, -c, MANTISSA_DIGITS, xs)

    xs += [
        _float64(xp, xp.finfo(xp.float64).eps),
        _float64(xp, -xp.finfo(xp.float64).eps),
        _float64(xp, xp.inf),
        _float64(xp, -xp.inf),
        _float64(xp, xp.finfo(xp.float64).max),
        _float64(xp, xp.finfo(xp.float64).min),
        _float64(xp, xp.finfo(xp.float64).smallest_normal),
        _float64(xp, -xp.finfo(xp.float64).smallest_normal),
        _float64(xp, xp.nan),
        _float64(xp, -xp.nan),
    ]

    return xp.stack(xs)


def _range_around_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[()], D, float64],
    n: int,
    out: list[ShapedArray[tuple[()], D, float64]],
) -> None:
    spacing_up = xp.nextafter(x, _float64(xp, xp.inf)) - x
    for i in range(n):
        out.append(mul_add_float64(xp, spacing_up, _float64(xp, i), x))

    spacing_down = xp.nextafter(x, _float64(xp, -xp.inf)) - x
    for i in range(n):
        out.append(mul_add_float64(xp, spacing_down, _float64(xp, i), x))


def check_unary_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs: ShapedArray[S, D, float64],
    ours: Callable[[ShapedArray[S, D, float64]], ShapedArray[S, D, float64]],
    reference: Callable[
        [numpy.ndarray[S, numpy.dtype[numpy.float64]]],
        numpy.ndarray[S, numpy.dtype[numpy.float64]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = xp.asarray(reference(numpy.asarray(xs)))

    assert ys1.shape == xs.shape
    assert ys1.dtype == xp.float64
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float64_as_uint64(xp, ys1) == _view_float64_as_uint64(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float64::{name}({xs[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, xs)[fi]):#016x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, ys1)[fi]):#016x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, ys2)[fi]):#016x})"
    )


def check_binary_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs1: ShapedArray[S, D, float64],
    xs2: ShapedArray[S, D, float64],
    ours: Callable[
        [ShapedArray[S, D, float64], ShapedArray[S, D, float64]],
        ShapedArray[S, D, float64],
    ],
    reference: Callable[
        [
            numpy.ndarray[S, numpy.dtype[numpy.float64]],
            numpy.ndarray[S, numpy.dtype[numpy.float64]],
        ],
        numpy.ndarray[S, numpy.dtype[numpy.float64]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = xp.asarray(reference(numpy.asarray(xs1), numpy.asarray(xs2)))

    assert ys1.shape == xs1.shape
    assert ys1.dtype == xp.float64
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float64_as_uint64(xp, ys1) == _view_float64_as_uint64(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float64::{name}({xs1[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, xs1)[fi]):#016x}, {xs2[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, xs2)[fi]):#016x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, ys1)[fi]):#016x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float64_as_uint64(xp, ys2)[fi]):#016x})"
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


def parse_worst_cases_unary_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    src: list[str],
) -> ShapedArray[tuple[int], D, float64]:
    cases = xp.asarray(
        numpy.loadtxt(src, dtype=numpy.float64, converters=_parse_float64)
    )
    assert cases.ndim == 1
    return cases


def parse_worst_cases_binary_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    src: list[str],
) -> tuple[ShapedArray[tuple[int], D, float64], ShapedArray[tuple[int], D, float64]]:
    xs1, xs2 = tuple(
        xp.asarray(x)
        for x in numpy.loadtxt(
            src,
            dtype=numpy.float64,
            delimiter=",",
            converters=_parse_float64,
            unpack=True,
        )
    )
    assert xs1.ndim == 1
    assert xs2.ndim == 1
    assert xs1.size == xs2.size
    return xs1, xs2
