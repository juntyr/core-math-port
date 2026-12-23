from collections.abc import Callable
from types import ModuleType
from typing import Final, Literal, assert_never

import numpy
from array_api.latest import ArrayNamespace
from array_api_compat import array_namespace

from core_math_array_api.utils import (
    Device,
    DType,
    ShapedArray,
    _float16,
    _view_float16_as_uint16,
    float16,
    int32,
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


def _patch(
    module: ModuleType, name: str, value: object, patched: set[ModuleType]
) -> None:
    if module in patched:
        return

    patched.add(module)

    if name in module.__dict__:
        module.__dict__[name] = value

    for entry in module.__dict__.values():
        if isinstance(entry, ModuleType):
            _patch(entry, name, value, patched)


def _setup_array_api_strict():
    import array_api_strict as xp_

    if getattr(xp_, "_patched", False):
        return xp_

    def view(self, /, dtype):
        return self.__class__._new(
            self._array.view(dtype._np_dtype), device=self.device
        )

    xp_._array_object.Array.view = view

    xp_.float16 = xp_._dtypes.DType("float16")
    _patch(xp_, "_all_dtypes", (*xp_._dtypes._all_dtypes, xp_.float16), set())
    _patch(
        xp_,
        "_real_numeric_dtypes",
        (*xp_._dtypes._real_numeric_dtypes, xp_.float16),
        set(),
    )
    _patch(xp_, "_numeric_dtypes", (*xp_._dtypes._numeric_dtypes, xp_.float16), set())
    _patch(
        xp_,
        "_real_floating_dtypes",
        (*xp_._dtypes._real_floating_dtypes, xp_.float16),
        set(),
    )
    _patch(xp_, "_floating_dtypes", (*xp_._dtypes._floating_dtypes, xp_.float16), set())
    xp_._dtypes._dtype_categories["all"] = xp_._dtypes._all_dtypes
    xp_._dtypes._dtype_categories["real numeric"] = xp_._dtypes._real_numeric_dtypes
    xp_._dtypes._dtype_categories["numeric"] = xp_._dtypes._numeric_dtypes
    xp_._dtypes._dtype_categories["real floating-point"] = (
        xp_._dtypes._real_floating_dtypes
    )
    xp_._dtypes._dtype_categories["floating-point"] = xp_._dtypes._floating_dtypes
    xp_._dtypes._promotion_table[(xp_.float16, xp_.float16)] = xp_.float16

    xp_.isnan = xp_._elementwise_functions._create_unary_func("isnan", "numeric")

    def exp2(x):
        return x.__class__._new(numpy.exp2(x._array), device=x.device)

    xp_.exp2 = exp2

    def frexp(x):
        return tuple(
            x.__class__._new(y, device=x.device) for y in numpy.frexp(x._array)
        )

    xp_.frexp = frexp

    xp_.patched = True

    return xp_


def check_unary_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs: ShapedArray[S, D, float16],
    ours: Callable[[ShapedArray[S, D, float16]], ShapedArray[S, D, float16]],
    reference: Callable[
        [numpy.ndarray[S, numpy.dtype[numpy.float16]]],
        numpy.ndarray[S, numpy.dtype[numpy.float16]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = xp.asarray(reference(numpy.asarray(xs)))

    assert ys1.shape == xs.shape
    assert ys1.dtype == _float16(xp)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float16_as_uint16(xp, ys1) == _view_float16_as_uint16(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float16::{name}({xs[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs)[fi]):#04x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys1)[fi]):#04x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys2)[fi]):#04x})"
    )


def check_unary_binary_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs: ShapedArray[S, D, float16],
    ours: Callable[
        [ShapedArray[S, D, float16]],
        tuple[ShapedArray[S, D, float16], ShapedArray[S, D, float16]],
    ],
    reference: Callable[
        [numpy.ndarray[S, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S, numpy.dtype[numpy.float16]],
            numpy.ndarray[S, numpy.dtype[numpy.float16]],
        ],
    ],
    name: str,
) -> None:
    ys11, ys12 = ours(xs)
    ys21, ys22 = tuple(xp.asarray(y) for y in reference(numpy.asarray(xs)))

    assert ys11.shape == xs.shape
    assert ys11.dtype == _float16(xp)
    assert ys12.shape == xs.shape
    assert ys12.dtype == _float16(xp)
    assert ys11.shape == ys21.shape
    assert ys11.dtype == ys21.dtype
    assert ys12.shape == ys22.shape
    assert ys12.dtype == ys22.dtype

    i1 = (_view_float16_as_uint16(xp, ys11) == _view_float16_as_uint16(xp, ys21)) | (
        xp.isnan(ys11) & xp.isnan(ys21)
    )
    fi1 = xp.argmax(xp.astype(~i1, xp.uint8))

    assert xp.all(i1), (
        f"{numpy.asarray(xp.mean(xp.astype(~i1, xp.float64))):.2%}: float16::{name}({xs[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs)[fi1]):#04x})[0] = ({ys11[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys11)[fi1]):#04x}) vs ({ys21[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys21)[fi1]):#04x})"
    )

    i2 = (_view_float16_as_uint16(xp, ys12) == _view_float16_as_uint16(xp, ys22)) | (
        xp.isnan(ys12) & xp.isnan(ys22)
    )
    fi2 = xp.argmax(xp.astype(~i2, xp.uint8))

    assert xp.all(i2), (
        f"{numpy.asarray(xp.mean(xp.astype(~i2, xp.float64))):.2%}: float16::{name}({xs[fi2]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs)[fi2]):#04x})[1] = ({ys12[fi2]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys12)[fi2]):#04x}) vs ({ys22[fi2]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys22)[fi2]):#04x})"
    )


def check_unary_binary_float16_int32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs: ShapedArray[S, D, float16],
    ours: Callable[
        [ShapedArray[S, D, float16]],
        tuple[ShapedArray[S, D, float16], ShapedArray[S, D, int32]],
    ],
    reference: Callable[
        [numpy.ndarray[S, numpy.dtype[numpy.float16]]],
        tuple[
            numpy.ndarray[S, numpy.dtype[numpy.float16]],
            numpy.ndarray[S, numpy.dtype[numpy.int32]],
        ],
    ],
    name: str,
) -> None:
    ys11, ys12 = ours(xs)
    ys21, ys22 = tuple(xp.asarray(y) for y in reference(numpy.asarray(xs)))

    assert ys11.shape == xs.shape
    assert ys11.dtype == _float16(xp)
    assert ys12.shape == xs.shape
    assert ys12.dtype == xp.int32
    assert ys11.shape == ys21.shape
    assert ys11.dtype == ys21.dtype
    assert ys12.shape == ys22.shape
    assert ys12.dtype == ys22.dtype

    i1 = (_view_float16_as_uint16(xp, ys11) == _view_float16_as_uint16(xp, ys21)) | (
        xp.isnan(ys11) & xp.isnan(ys21)
    )
    fi1 = xp.argmax(xp.astype(~i1, xp.uint8))

    assert xp.all(i1), (
        f"{numpy.asarray(xp.mean(xp.astype(~i1, xp.float64))):.2%}: float16::{name}({xs[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs)[fi1]):#04x})[0] = ({ys11[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys11)[fi1]):#04x}) vs ({ys21[fi1]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys21)[fi1]):#04x})"
    )

    i2 = ys12 == ys22
    fi2 = xp.argmax(xp.astype(~i2, xp.uint8))

    assert xp.all(i2), (
        f"{numpy.asarray(xp.mean(xp.astype(~i2, xp.float64))):.2%}: float16::{name}({xs[fi2]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs)[fi2]):#04x})[1] = {ys12[fi2]} vs {ys22[fi2]}"
    )


def check_binary_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs1: ShapedArray[S, D, float16],
    xs2: ShapedArray[S, D, float16],
    ours: Callable[
        [ShapedArray[S, D, float16], ShapedArray[S, D, float16]],
        ShapedArray[S, D, float16],
    ],
    reference: Callable[
        [
            numpy.ndarray[S, numpy.dtype[numpy.float16]],
            numpy.ndarray[S, numpy.dtype[numpy.float16]],
        ],
        numpy.ndarray[S, numpy.dtype[numpy.float16]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = xp.asarray(reference(numpy.asarray(xs1), numpy.asarray(xs2)))

    assert ys1.shape == xs1.shape
    assert ys1.dtype == _float16(xp)
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float16_as_uint16(xp, ys1) == _view_float16_as_uint16(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float16::{name}({xs1[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs1)[fi]):#04x}, {xs2[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, xs2)[fi]):#04x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys1)[fi]):#04x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float16_as_uint16(xp, ys2)[fi]):#04x})"
    )
