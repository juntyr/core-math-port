from collections.abc import Callable
from types import ModuleType

import numpy
from array_api.latest import ArrayNamespace

from core_math_array_api.utils import (
    Device,
    DType,
    ShapedArray,
    _float16,
    _view_float16_as_uint16,
    float16,
)


def get_xp() -> ArrayNamespace[ShapedArray, DType, Device]:
    return _get_xp()  # type: ignore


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


def _get_xp():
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

    print(ys1.shape, ys2.shape)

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
