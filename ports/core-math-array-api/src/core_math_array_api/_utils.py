import functools
from collections.abc import Callable
from types import EllipsisType
from typing import Protocol, TypeGuard, TypeVar, Unpack

from array_api.latest import Array, ArrayNamespace
from array_api_compat import array_namespace as _array_namespace
from array_api_extra import apply_where, at


class Device(Protocol): ...


class DType(Protocol): ...


class bool(DType, Protocol): ...


class uint16(DType, Protocol): ...


class int32(DType, Protocol): ...


class uint32(DType, Protocol): ...


class int64(DType, Protocol): ...


class uint64(DType, Protocol): ...


class uint128(DType, Protocol): ...


class usize(DType, Protocol): ...


class float16(DType, Protocol): ...


class float32(DType, Protocol): ...


class float64(DType, Protocol): ...


class floating_exception(DType, Protocol): ...


S_co = TypeVar("S_co", bound=tuple[int, ...], covariant=True)
D_co = TypeVar("D_co", bound=Device, covariant=True)
T_co = TypeVar("T_co", bound=DType, covariant=True)


# FIXME: https://github.com/34j/types-array-api/issues/504
# Type variables should be explicitly covariant
class ShapedArray(Array[T_co, D_co], Protocol[S_co, D_co, T_co]):  # type: ignore[misc,type-var]
    @property
    def shape(self) -> S_co: ...


def array_namespace[S: tuple[int, ...], D: Device](
    *xs: ShapedArray[S, D, DType],
) -> ArrayNamespace[ShapedArray, DType, D]:
    return _array_namespace(*xs)


class Constant[S: tuple[int, ...], T: DType]:
    __slots__ = ("_make",)
    _make: Callable[
        [ArrayNamespace[ShapedArray, DType, Device], Device, tuple[()]],
        ShapedArray[S, Device, T],
    ]

    def __init__(
        self,
        make: Callable[
            [ArrayNamespace[ShapedArray, DType, Device], Device, tuple[()]],
            ShapedArray[S, Device, T],
        ],
    ) -> None:
        self._make = make

    @functools.cache  # noqa: B019
    def __call__[D: Device](
        self, xp: ArrayNamespace[ShapedArray, DType, D], device: D
    ) -> ShapedArray[S, D, T]:
        return self._make(xp, device, ())  # type: ignore[arg-type,return-value]

    @staticmethod
    def eval[D: Device](
        xp: ArrayNamespace[ShapedArray, DType, D],
        device: D,
        this: "Constant[S, T] | ShapedArray[S, D, T]",
    ) -> ShapedArray[S, D, T]:
        if isinstance(this, Constant):
            return this(xp, device)  # type: ignore[arg-type]
        return this


# FIXME: bound param spec
def _apply_where[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond_: ShapedArray[S, D, bool],
    then_: Callable[P, ShapedArray[S, D, T]],
    else_: ShapedArray[S, D, T],
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    return apply_where(cond_, args, then_, fill_value=else_, kwargs=kwargs, xp=xp)  # type: ignore[call-overload]


def _apply_where_with_out[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond_: ShapedArray[S, D, bool],
    then_: Callable[P, ShapedArray[S, D, T]],
    else_: ShapedArray[S, D, T],
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    kwargs.pop("shape")

    nargs: int = len(args)
    all_keys: list[str] = list(kwargs.keys())
    all_args_unwrapped: list = []
    all_uint128_args: list[int] = []
    all_uint128_outs: list[int] = []
    all_out_args: list[int] = []

    all_else_unwrapped: list = []
    if _ShapedArrayUint128.isinstance(else_):
        all_else_unwrapped.append(_uint128_high(xp, else_))
        all_else_unwrapped.append(_uint128_low(xp, else_))
    else:
        all_else_unwrapped.append(else_)

    j = 0
    for i, arg in enumerate([*args, *kwargs.values()]):
        is_out = False
        if isinstance(arg, list):
            (arg,) = arg
            all_out_args.append(i)
            is_out = True
        if _ShapedArrayUint128.isinstance(arg):
            high: ShapedArray[tuple[int, ...], D, uint128] = _uint128_high(xp, arg)
            low: ShapedArray[tuple[int, ...], D, uint128] = _uint128_low(xp, arg)
            all_args_unwrapped.append(high)
            all_args_unwrapped.append(low)
            all_uint128_args.append(i)
            if is_out:
                all_else_unwrapped.append(high)
                all_else_unwrapped.append(low)
                all_uint128_outs.append(j)
        else:
            all_args_unwrapped.append(arg)
            if is_out:
                all_else_unwrapped.append(arg)
        if is_out:
            j += 1

    all_out_dtypes: list[DType] = [arg.dtype for arg in all_else_unwrapped]
    all_out_dtype = all_out_dtypes[0]
    for dtype in all_out_dtypes[1:]:
        all_out_dtype = _promote_aggressive(xp, all_out_dtype, dtype)

    def then_wrapped(*args) -> ShapedArray[tuple[int, Unpack[S]], D, T]:  # type: ignore[valid-type] # noqa: UP044
        if len(args) == 0:
            some, subset, shape = None, slice(None), ()
        else:
            some = args[0]
            subset = slice(0, some.size // len(all_else_unwrapped))
            shape = some[subset].shape

        i = 0
        all_args: list = []
        while i < len(args):
            if len(all_args) in all_uint128_args:
                high, low = args[i][subset], args[i + 1][subset]
                arg = uint128_from_high_low(xp, high, low)
                i += 2
            else:
                arg = args[i][subset]
                i += 1
            if len(all_args) in all_out_args:
                arg = [arg]  # type: ignore[assignment]
            all_args.append(arg)

        out = then_(
            *args[:nargs],
            **{key: arg for key, arg in zip(all_keys, all_args[nargs:])},
            shape=shape,  # type: ignore[arg-type]
        )

        all_out_stack = []
        if _ShapedArrayUint128.isinstance(else_):
            high, low = _uint128_high(xp, out), _uint128_low(xp, out)
            all_out_stack.append(high)
            all_out_stack.append(low)
        else:
            all_out_stack.append(out)

        for i, arg in enumerate(all_args):
            if i not in all_out_args:
                continue
            (arg,) = arg
            if i in all_uint128_args:
                high, low = _uint128_high(xp, arg), _uint128_low(xp, arg)
                all_out_stack.append(high)
                all_out_stack.append(low)
            else:
                all_out_stack.append(arg)

        all_out_stack = [xp.astype(arg, all_out_dtype) for arg in all_out_stack]

        return xp.reshape(xp.stack(all_out_stack), (-1,))

    stacked_shape: tuple[int, ...] = xp.broadcast_shapes(  # type: ignore[assignment]
        cond_.shape,
        *(arg.shape for arg in all_args_unwrapped),
        *(out.shape for out in all_else_unwrapped),
    )
    stacked_shape = (len(all_else_unwrapped), *stacked_shape)

    all_else_unwrapped = [xp.astype(arg, all_out_dtype) for arg in all_else_unwrapped]

    stacked_else = xp.stack(
        [xp.broadcast_to(arg, stacked_shape[1:]) for arg in all_else_unwrapped]
    )

    outs = xp.unstack(
        _apply_where(
            xp,
            xp.broadcast_to(cond_, stacked_shape),
            then_wrapped,
            stacked_else,
            ...,
            *(xp.broadcast_to(arg, stacked_shape) for arg in all_args_unwrapped),
        )
    )

    i = 0
    if _ShapedArrayUint128.isinstance(else_):
        high, low = outs[i], outs[i + 1]
        high = xp.astype(high, all_out_dtypes[i])
        low = xp.astype(low, all_out_dtypes[i + 1])
        out = uint128_from_high_low(xp, high, low)
        i += 2
    else:
        out = xp.astype(outs[i], all_out_dtypes[i])
        i += 1

    j = 0
    while i < len(outs):
        if j in all_uint128_outs:
            high, low = outs[i], outs[i + 1]
            high = xp.astype(high, all_out_dtypes[i])
            low = xp.astype(low, all_out_dtypes[i + 1])
            oarg = uint128_from_high_low(xp, high, low)
            i += 2
        else:
            oarg = xp.astype(outs[i], all_out_dtypes[i])
            i += 1
        k = all_out_args[j]
        if k < nargs:
            args[k][0] = oarg  # type: ignore[index]
        else:
            kwargs[all_keys[k - nargs]][0] = oarg  # type: ignore[index]
        j += 1

    return out  # type: ignore[return-value]


def _promote_aggressive[D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], a: DType, b: DType
) -> DType:
    return _agressive_promoters(xp)[(a, b)]  # type: ignore[arg-type]


@functools.cache
def _agressive_promoters[D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
) -> dict[tuple[DType, DType], DType]:
    lut = {}

    try:
        float16 = _float16(xp)
    except Exception:  # noqa: BLE001
        float16 = None

    boolean = (xp.bool,)
    integer = (
        xp.uint8,
        xp.int8,
        xp.uint16,
        xp.int16,
        xp.uint32,
        xp.int32,
        xp.uint64,
        xp.int64,
    )
    floating = (
        *([] if float16 is None else [float16]),
        xp.float32,
        xp.float64,
    )

    dtypes = (*boolean, *integer, *floating)

    float_from_ints = {
        **({} if float16 is None else {float16: (xp.uint8, xp.int8)}),
        xp.float32: (xp.uint8, xp.int8, xp.uint16, xp.int16),
        xp.float64: (xp.uint8, xp.int8, xp.uint16, xp.int16, xp.uint32, xp.int32),
    }

    int_to_float = {
        xp.uint16: xp.float32,
        xp.int16: xp.float32,
        xp.uint32: xp.float64,
        xp.int32: xp.float64,
    }

    for a in dtypes:
        a_bool = a in boolean
        a_int = a in integer
        a_float = a in floating

        for b in dtypes:
            b_bool = b in boolean
            b_int = b in integer
            b_float = b in floating

            if (a_bool and b_bool) or (a_int and b_int) or (a_float and b_float):
                try:
                    lut[(a, b)] = xp.result_type(a, b)
                except Exception:  # noqa: BLE001, S110
                    pass
            elif a_bool and (b_int or b_float):
                lut[(a, b)] = b
            elif b_bool and (a_int or a_float):
                lut[(a, b)] = a
            elif a_int and b_float:
                if a in float_from_ints[b]:
                    lut[(a, b)] = b
                elif (c := int_to_float.get(a)) is not None:
                    lut[(a, b)] = c
            elif b_int and a_float:
                if b in float_from_ints[a]:
                    lut[(a, b)] = a
                elif (c := int_to_float.get(b)) is not None:
                    lut[(a, b)] = c
            else:
                raise RuntimeError(f"unsupported promotion derivation {a} {b}")

    return {
        (xp.zeros((), dtype=a).dtype, xp.zeros((), dtype=b).dtype): xp.zeros(
            (), dtype=c
        ).dtype
        for (a, b), c in lut.items()
    }


# FIXME: bound param spec
def _apply_where_else[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond_: ShapedArray[S, D, bool],
    then_: Callable[P, ShapedArray[S, D, T]],
    else_: Callable[P, ShapedArray[S, D, T]],
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    return apply_where(cond_, args, then_, else_, kwargs=kwargs, xp=xp)  # type: ignore[call-overload]


def _apply_where_else_fill[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond: ShapedArray[S, D, bool],
    then: Callable[P, ShapedArray[S, D, T]],
    fill: ShapedArray[tuple[()], D, T] | complex,
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    return apply_where(cond, args, then, fill_value=fill, kwargs=kwargs, xp=xp)  # type: ignore[call-overload]


def _apply_where_unit_with_out[S: tuple[int, ...], D: Device, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond_: ShapedArray[S, D, bool],
    then_: Callable[P, None],
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> None:
    fill_dtype = None
    fill_device = None
    for arg in [*args, *[arg for key, arg in kwargs.items() if key != "shape"]]:
        if not isinstance(arg, list):
            if fill_device is None:
                fill_device = arg.device  # type: ignore[attr-defined]
            continue
        (arg,) = arg
        if _ShapedArrayUint128.isinstance(arg):
            arg = _uint128_high(xp, arg)
        fill_dtype = arg.dtype
        fill_device = arg.device
        break

    else_ = xp.zeros(
        (), dtype=xp.uint8 if fill_dtype is None else fill_dtype, device=fill_device
    )

    def wrapped_then(*args: P.args, **kwargs: P.kwargs):
        shape: tuple[int, ...] = kwargs["shape"]  # type: ignore[assignment]

        then_(*args, **kwargs)

        return xp.zeros(
            shape,
            dtype=xp.uint8 if fill_dtype is None else fill_dtype,
            device=fill_device,
        )

    _apply_where_with_out(xp, cond_, wrapped_then, else_, ..., *args, **kwargs)

    return None  # noqa: RET501, PLR1711


def _assign_where[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
    b: ShapedArray[tuple[()], D, T],
) -> ShapedArray[S, D, T]:
    return at(a, cond).set(b, xp=xp)  # type: ignore[arg-type,return-value]


def _assign_multiply_where[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
    b: ShapedArray[tuple[()], D, T],
) -> ShapedArray[S, D, T]:
    return at(a, cond).multiply(b, xp=xp)  # type: ignore[arg-type,return-value]


def _assign_pre_decrement[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
) -> ShapedArray[S, D, T]:
    return at(a, cond).subtract(1, xp=xp)  # type: ignore[arg-type,return-value]


def _assign_pre_increment[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
) -> ShapedArray[S, D, T]:
    return at(a, cond).add(1, xp=xp)  # type: ignore[arg-type,return-value]


def _cast_bool[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, T]
) -> ShapedArray[S, D, bool]:
    assert xp.isdtype(x.dtype, xp.bool)
    return x


def _index_array[N: int, S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[N], D, T],
    index: ShapedArray[S, D, usize],
) -> ShapedArray[S, D, T]:
    return x[index]  # type: ignore[index,return-value]


def _index_array_uint128[N: int, S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[N], D, uint128],
    index: ShapedArray[S, D, usize],
) -> ShapedArray[S, D, uint128]:
    x = _ShapedArrayUint128.unmark(x)

    # FIXME
    if (type(x).__module__ == "array_api_strict") or (
        type(x).__module__.startswith("array_api_strict.")
    ):
        indexed = type(x)._new(x._array[:, index._array], device=x.device)  # type: ignore[attr-defined]
    else:
        indexed = x[:, index]  # type: ignore[index]

    return _ShapedArrayUint128.mark(indexed)


def _frexp_exp_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    frexp = xp.frexp  # type: ignore[attr-defined]

    # safe cast from integer type to a larger integer type,
    _, exp = frexp(xp.astype(x, xp.float64))

    # then lossless truncation of the exponent
    return xp.astype(exp, xp.uint32)


def _frexp_exp_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint32]:
    high_exp = _frexp_exp_uint32(xp, xp.astype(x >> 32, xp.uint32))
    low_exp = _frexp_exp_uint32(xp, xp.astype(x & 0xFFFFFFFF, xp.uint32))

    high_exp += 32

    return xp.where(_cast_bool(xp, high_exp > 32), high_exp, low_exp)


def _ldexp_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, float64],
    exp: ShapedArray[S, D, int32],
) -> ShapedArray[S, D, float64]:
    ldexp = xp.ldexp  # type: ignore[attr-defined]
    return ldexp(x, exp)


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
    exp = _frexp_exp_uint64(xp, x)
    return 64 - exp


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    x_lowest_bit = x & -x
    exp = _frexp_exp_uint32(xp, x_lowest_bit)
    return _apply_where_else_fill(
        xp, _cast_bool(xp, x > 0), lambda exp: exp - 1, 0, ..., exp=exp
    )


# https://stackoverflow.com/a/79189999
def count_trailing_zeros_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint32]:
    x_lowest_bit = x & -x
    exp = _frexp_exp_uint64(xp, x_lowest_bit)
    return _apply_where_else_fill(
        xp, _cast_bool(xp, x > 0), lambda exp: exp - 1, 0, ..., exp=exp
    )


def _bitwise_count[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, DType],
) -> ShapedArray[S, D, uint32]:
    bitwise_count = xp.bitwise_count  # type: ignore[attr-defined]
    return xp.astype(bitwise_count(x), xp.uint32)


def _float16(xp: ArrayNamespace) -> float16:
    return xp.float16  # type: ignore[attr-defined]


def _view_uint16_as_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint16]
) -> ShapedArray[S, D, float16]:
    view = x.view  # type: ignore[attr-defined]
    return view(_float16(xp))


def _view_float16_as_uint16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float16]
) -> ShapedArray[S, D, uint16]:
    view = x.view  # type: ignore[attr-defined]
    return view(xp.uint16)


def _view_float32_as_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float32]
) -> ShapedArray[S, D, uint32]:
    view = x.view  # type: ignore[attr-defined]
    return view(xp.uint32)


def _view_uint32_as_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint32]
) -> ShapedArray[S, D, float32]:
    view = x.view  # type: ignore[attr-defined]
    return view(xp.float32)


def _view_float64_as_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float64]
) -> ShapedArray[S, D, uint64]:
    view = x.view  # type: ignore[attr-defined]
    return view(xp.uint64)


def _view_uint64_as_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint64]
) -> ShapedArray[S, D, float64]:
    view = x.view  # type: ignore[attr-defined]
    return view(xp.float64)


def _fmin[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    b: ShapedArray[S, D, T],
) -> ShapedArray[S, D, T]:
    fmin = xp.fmin  # type: ignore[attr-defined]
    return fmin(a, b)


def _fmax[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    b: ShapedArray[S, D, T],
) -> ShapedArray[S, D, T]:
    fmax = xp.fmax  # type: ignore[attr-defined]
    return fmax(a, b)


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
    exp2 = xp.exp2  # type: ignore[attr-defined]
    return exp2(x)


@functools.cache
def _exp2_const_float64_impl[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    device: D,
    e: int,
) -> ShapedArray[tuple[()], D, float64]:
    return _exp2_float64(xp, xp.asarray(e, dtype=xp.float64, device=device))


def _exp2_const_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    device: D,
    e: int,
) -> ShapedArray[tuple[()], D, float64]:
    return _exp2_const_float64_impl(xp, device, e)  # type: ignore[arg-type]


# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def mul_add_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
    b: ShapedArray[S, D, float64],
    c: ShapedArray[S, D, float64],
) -> ShapedArray[S, D, float64]:
    # (a-e): calculate the final result as if done normally
    test_result = xp.abs(a * b + c)

    avoid_subnormal_bias = _exp2_const_float64(xp, test_result.device, 110)

    # (a-e): bias if the result goes too low or too high
    bias = xp.where(
        (test_result < _exp2_const_float64(xp, test_result.device, -500))
        & (
            xp.maximum(xp.maximum(a, b), c)
            < _exp2_const_float64(xp, test_result.device, 800)
        ),
        avoid_subnormal_bias,
        xp.where(
            xp.isinf(test_result),
            _exp2_const_float64(xp, test_result.device, -55),
            xp.asarray(1, dtype=xp.float64, device=test_result.device),
        ),
    )

    # (a-e): calculate using the bias
    ab, ab_err = _mul_with_error_float64(xp, a * bias, b)
    abc, abc_err = _add_with_error_float64(xp, ab, c * bias)

    def a_b(
        a: ShapedArray[S, D, float64],
        b: ShapedArray[S, D, float64],
        c: ShapedArray[S, D, float64],
        bias: ShapedArray[S, D, float64],
        abc: ShapedArray[S, D, float64],
        ab_err: ShapedArray[S, D, float64],
        abc_err: ShapedArray[S, D, float64],
    ) -> ShapedArray[S, D, float64]:
        return xp.where(
            xp.isinf(c) & xp.isfinite(a) & xp.isfinite(b),
            # handle the case of "a multiply of two finite values hit infinity
            # even *with* the bias, but c is the opposite infinity" case and
            # return the correct result of "c"
            c,  # (a)
            # otherwise just return the infinity or Nan directly
            abc,  # (b)
        )

    def c_d_e(
        a: ShapedArray[S, D, float64],
        b: ShapedArray[S, D, float64],
        c: ShapedArray[S, D, float64],
        bias: ShapedArray[S, D, float64],
        abc: ShapedArray[S, D, float64],
        ab_err: ShapedArray[S, D, float64],
        abc_err: ShapedArray[S, D, float64],
    ) -> ShapedArray[S, D, float64]:
        # (c-e): odd-round the intermediate error result
        err = _odd_rounded_add_float64(xp, ab_err, abc_err)

        # (c-e): multiply the smallest-representable normalised value by our avoid-
        # subnormal bias; any (biased) value below this will go subnormal
        subnorm_threshold = (
            _exp2_const_float64(xp, test_result.device, -1022) * avoid_subnormal_bias
        )

        def c_d(
            bias: ShapedArray[S, D, float64],
            abc: ShapedArray[S, D, float64],
            err: ShapedArray[S, D, float64],
        ) -> ShapedArray[S, D, float64]:
            # (c-d)
            final_sum, final_sum_err = _add_with_error_float64(xp, abc, err)

            # (c-d): half of subnorm_threshold; any value between subnorm_threshold and
            # one_bit_subnormal_threshold will only lose a single bit of precision
            # when the bias is removed, which requires some extra care
            one_bit_subnormal_threshold = subnorm_threshold * 0.5

            def c_(
                bias: ShapedArray[S, D, float64],
                final_sum: ShapedArray[S, D, float64],
                final_sum_err: ShapedArray[S, D, float64],
            ) -> ShapedArray[S, D, float64]:
                # (c): split into halves
                rh, rl = _split_float64(xp, final_sum)

                # (c): add the error term into the LOW part of our split value
                rl = _odd_rounded_add_float64(xp, rl, final_sum_err)

                # (c): divide out the bias from both halves (which will cause rl to
                # round to its final, correctly-rounded value) then sum them
                # together (which is perfectly representable)
                rh /= bias
                rl /= bias

                return rh + rl  # (c)

            def d_(
                bias: ShapedArray[S, D, float64],
                final_sum: ShapedArray[S, D, float64],
                final_sum_err: ShapedArray[S, D, float64],
            ) -> ShapedArray[S, D, float64]:
                # (d): for more-than-one-bit subnormals, we do an odd-rounded addition
                # of the error term and then divide out the bias, doing full
                # rounding just once
                final_sum = _round_to_odd_float64(xp, final_sum, final_sum_err)

                return final_sum / bias  # (d)

            return _apply_where_else(
                xp,
                xp.abs(final_sum) >= one_bit_subnormal_threshold,
                c_,
                d_,
                ...,
                bias=bias,
                final_sum=final_sum,
                final_sum_err=final_sum_err,
            )

        def e_(
            bias: ShapedArray[S, D, float64],
            abc: ShapedArray[S, D, float64],
            err: ShapedArray[S, D, float64],
        ) -> ShapedArray[S, D, float64]:
            # (e): not subnormal, so we can calculate our final result normally and un-
            # bias the result
            return (abc + err) / bias  # (e)

        return _apply_where_else(
            xp,
            (bias == avoid_subnormal_bias) & (xp.abs(abc) < subnorm_threshold),  # type: ignore[operator]
            c_d,
            e_,
            ...,
            bias=bias,
            abc=abc,
            err=err,
        )

    return _apply_where_else(
        xp,
        # check for infinity or NaN
        xp.isfinite(abc),
        c_d_e,
        a_b,
        ...,
        a=a,
        b=b,
        c=c,
        bias=bias,
        abc=abc,
        ab_err=ab_err,
        abc_err=abc_err,
    )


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
    err = _apply_where(
        xp, _cast_bool(xp, (sum == 0) & (err == 0)), xp.copysign, err, ..., err, sum
    )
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
    is_exact = ~xp.isfinite(x) | (e == 0)
    # the mantissa is already odd
    is_odd = (xu & 1) != 0

    return _apply_where(
        xp,
        _cast_bool(xp, ~(is_exact | is_odd)),
        lambda x, xu, e: _view_uint32_as_float32(
            xp,
            _apply_where_else(
                xp,
                # choose the rounding direction depending on the signs of x and e
                _cast_bool(xp, (e > 0) ^ (x < 0)),
                lambda xu: xu + 1,
                lambda xu: xu - 1,
                ...,
                xu=xu,
            ),
        ),
        x,
        ...,
        x=x,
        xu=xu,
        e=e,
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
    err = _apply_where(
        xp, _cast_bool(xp, (sum == 0) & (err == 0)), xp.copysign, err, ..., err, sum
    )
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
    is_exact = ~xp.isfinite(x) | (e == 0)
    # the mantissa is already odd
    is_odd = (xu & 1) != 0

    return _apply_where(
        xp,
        _cast_bool(xp, ~(is_exact | is_odd)),
        lambda x, xu, e: _view_uint64_as_float64(
            xp,
            _apply_where_else(
                xp,
                # choose the rounding direction depending on the signs of x and e
                _cast_bool(xp, (e > 0) ^ (x < 0)),
                lambda xu: xu + 1,
                lambda xu: xu - 1,
                ...,
                xu=xu,
            ),
        ),
        x,
        ...,
        x=x,
        xu=xu,
        e=e,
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


# 2Mul / 2Prod: Dekker's product
# https://drilian.com/posts/2025.01.02-emulating-the-fmadd-instruction-part-2-64-bit-floats/
def _mul_with_error_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
    b: ShapedArray[S, D, float64],
) -> tuple[ShapedArray[S, D, float64], ShapedArray[S, D, float64]]:
    product = a * b

    sa = a
    sb = b

    # scale factors to avoid overflow in split_float64
    # scaling suggested by Google Search AI mode based on
    # https://members.loria.fr/PZimmermann/papers/split.pdf
    overflow_possible = xp.abs(product) >= _exp2_const_float64(xp, product.device, -969)
    a_overflow = xp.abs(a) >= _exp2_const_float64(xp, product.device, 996)
    b_overflow = xp.abs(b) >= _exp2_const_float64(xp, product.device, 996)
    sa = _assign_multiply_where(
        xp,
        sa,
        overflow_possible & a_overflow,
        _exp2_const_float64(xp, product.device, -28),
    )
    sa = _assign_multiply_where(
        xp,
        sa,
        overflow_possible & b_overflow,
        _exp2_const_float64(xp, product.device, 28),
    )
    sb = _assign_multiply_where(
        xp,
        sb,
        overflow_possible & a_overflow,
        _exp2_const_float64(xp, product.device, 28),
    )
    sb = _assign_multiply_where(
        xp,
        sb,
        overflow_possible & b_overflow,
        _exp2_const_float64(xp, product.device, -28),
    )

    ah, al = _split_float64(xp, sa)
    bh, bl = _split_float64(xp, sb)

    # parentheses demonstrate the precise order these operations must occur in
    err = (((ah * bh - product) + ah * bl) + al * bh) + al * bl

    # the error for non-finite products is moot
    # the error for zero products is zero or underflows to zero
    err = _assign_where(
        xp,
        err,
        ~xp.isfinite(product) | (product == 0),
        xp.zeros((), dtype=xp.float64, device=err.device),
    )

    # Juniper Tyree: x * -0.0 = -0.0 (+ -0.0)
    err = _apply_where(
        xp,
        _cast_bool(xp, (product == 0) & (err == 0)),
        xp.copysign,
        err,
        ...,
        err,
        product,
    )

    return product, err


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
    return xp.round(
        _apply_where(
            xp,
            _cast_bool(xp, (a % 1) == 0.5),
            lambda a: xp.nextafter(a, xp.copysign(xp.inf, a)),
            a,
            ...,
            a=a,
        )
    )


def round_ties_away_from_zero_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, float64],
) -> ShapedArray[S, D, float64]:
    return xp.round(
        _apply_where(
            xp,
            _cast_bool(xp, (a % 1) == 0.5),
            lambda a: xp.nextafter(a, xp.copysign(xp.inf, a)),
            a,
            ...,
            a=a,
        )
    )


class _ShapedArrayUint128[S: tuple[int, ...], D: Device]:
    __slots__: tuple[str, ...] = ("_array",)
    _array: ShapedArray[S, D, uint128]

    def __init__(self, a: ShapedArray[S, D, uint128]) -> None:
        self._array = a

    @staticmethod
    def mark(a: ShapedArray[S, D, uint128]) -> ShapedArray[S, D, uint128]:
        return _ShapedArrayUint128(a)  # type: ignore[return-value]

    @staticmethod
    def unmark(a: ShapedArray[S, D, uint128]) -> ShapedArray[S, D, uint128]:
        assert isinstance(a, _ShapedArrayUint128)
        return a._array

    @staticmethod
    def isinstance[T: DType](
        a: object | ShapedArray[S, D, T],
    ) -> TypeGuard[ShapedArray[S, D, uint128]]:
        return isinstance(a, _ShapedArrayUint128)


def _copy_array[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D], a: ShapedArray[S, D, T]
) -> ShapedArray[S, D, T]:
    if _ShapedArrayUint128.isinstance(a):
        return _ShapedArrayUint128.mark(  # type: ignore[return-value]
            xp.asarray(_ShapedArrayUint128.unmark(a), copy=True)
        )
    return xp.asarray(a, copy=True)


def uint128_from_high_low[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    h: ShapedArray[S, D, uint64],
    l: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint128]:
    return _ShapedArrayUint128.mark(xp.stack((h, l), axis=0))


def _uint128_low[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint64]:
    return _ShapedArrayUint128.unmark(a)[1, ...]


def _uint128_high[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint64]:
    return _ShapedArrayUint128.unmark(a)[0, ...]


def uint128_as_int32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, int32]:
    return xp.astype(_uint128_low(xp, a), xp.int32)


def uint128_as_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint64]:
    return _uint128_low(xp, a)


def int32_as_uint128[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, int32],
) -> ShapedArray[S, D, uint128]:
    low = xp.astype(a, xp.uint64)
    high = xp.where(
        a < 0,
        xp.asarray(0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=a.device),
        xp.asarray(0, dtype=xp.uint64, device=a.device),
    )
    return uint128_from_high_low(xp, high, low)


def int64_as_uint128[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, int64],
) -> ShapedArray[S, D, uint128]:
    low = xp.astype(a, xp.uint64)
    high = xp.where(
        a < 0,
        xp.asarray(0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=a.device),
        xp.asarray(0, dtype=xp.uint64, device=a.device),
    )
    return uint128_from_high_low(xp, high, low)


def uint128_zero[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    shape: S,
    device: D,
) -> ShapedArray[S, D, uint128]:
    return uint128_from_high_low(
        xp,
        xp.zeros(shape, dtype=xp.uint64, device=device),
        xp.zeros(shape, dtype=xp.uint64, device=device),
    )


def uint128_from_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint128]:
    return uint128_from_high_low(xp, xp.zeros_like(a), a)


def uint128_bitwise_and[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return _ShapedArrayUint128.mark(
        _ShapedArrayUint128.unmark(a) & _ShapedArrayUint128.unmark(b)
    )


def uint128_bitwise_or[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return _ShapedArrayUint128.mark(
        _ShapedArrayUint128.unmark(a) | _ShapedArrayUint128.unmark(b)
    )


def uint128_bitwise_xor[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return _ShapedArrayUint128.mark(
        _ShapedArrayUint128.unmark(a) ^ _ShapedArrayUint128.unmark(b)
    )


def uint128_where[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    condition: ShapedArray[S, D, bool],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return uint128_from_high_low(
        xp,
        xp.where(condition, _uint128_high(xp, a), _uint128_high(xp, b)),
        xp.where(condition, _uint128_low(xp, a), _uint128_low(xp, b)),
    )


def uint128_greater[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) > _uint128_high(xp, b))
        | (
            (_uint128_high(xp, a) == _uint128_high(xp, b))
            & (_uint128_low(xp, a) > _uint128_low(xp, b))
        ),
    )


def uint128_greater_equal[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) > _uint128_high(xp, b))
        | (
            (_uint128_high(xp, a) == _uint128_high(xp, b))
            & (_uint128_low(xp, a) >= _uint128_low(xp, b))
        ),
    )


def uint128_less[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) < _uint128_high(xp, b))
        | (
            (_uint128_high(xp, a) == _uint128_high(xp, b))
            & (_uint128_low(xp, a) < _uint128_low(xp, b))
        ),
    )


def uint128_less_equal[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) < _uint128_high(xp, b))
        | (
            (_uint128_high(xp, a) == _uint128_high(xp, b))
            & (_uint128_low(xp, a) <= _uint128_low(xp, b))
        ),
    )


def uint128_equal[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) == _uint128_high(xp, b))
        & (_uint128_low(xp, a) == _uint128_low(xp, b)),
    )


def uint128_not_equal[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, bool]:
    return _cast_bool(
        xp,
        (_uint128_high(xp, a) != _uint128_high(xp, b))
        | (_uint128_low(xp, a) != _uint128_low(xp, b)),
    )


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_shift_left[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    bhigh, blow = _uint128_high(xp, b), _uint128_low(xp, b)
    shift = blow

    ahigh, alow = _uint128_high(xp, a), _uint128_low(xp, a)

    shigh = _apply_where_else_fill(
        xp,
        _cast_bool(xp, (shift < 128) & (bhigh == 0)),
        lambda alow, ahigh, shift: _apply_where_else(
            xp,
            _cast_bool(xp, shift >= 64),
            lambda alow, ahigh, shift: alow << (shift - 64),
            lambda alow, ahigh, shift: _apply_where(
                xp,
                _cast_bool(xp, shift > 0),
                lambda alow, ahigh, shift: (ahigh << shift) | (alow >> (64 - shift)),
                ahigh,
                ...,
                alow=alow,
                ahigh=ahigh,
                shift=shift,
            ),
            ...,
            alow=alow,
            ahigh=ahigh,
            shift=shift,
        ),
        0,
        ...,
        alow=alow,
        ahigh=ahigh,
        shift=shift,
    )
    slow = _apply_where_else_fill(
        xp,
        _cast_bool(xp, (shift < 64) & (bhigh == 0)),
        lambda alow, shift: alow << shift,
        0,
        ...,
        alow=alow,
        shift=shift,
    )

    return uint128_from_high_low(xp, shigh, slow)


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_shift_right[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    bhigh, blow = _uint128_high(xp, b), _uint128_low(xp, b)
    shift = blow

    ahigh, alow = _uint128_high(xp, a), _uint128_low(xp, a)

    shigh = _apply_where_else_fill(
        xp,
        _cast_bool(xp, (shift < 64) & (bhigh == 0)),
        lambda ahigh, shift: ahigh >> shift,
        0,
        ...,
        ahigh=ahigh,
        shift=shift,
    )
    slow = _apply_where_else_fill(
        xp,
        _cast_bool(xp, (shift < 128) & (bhigh == 0)),
        lambda alow, ahigh, shift: _apply_where_else(
            xp,
            _cast_bool(xp, shift >= 64),
            lambda alow, ahigh, shift: ahigh >> (shift - 64),
            lambda alow, ahigh, shift: _apply_where(
                xp,
                _cast_bool(xp, shift > 0),
                lambda alow, ahigh, shift: (ahigh << (64 - shift)) | (alow >> shift),
                alow,
                ...,
                alow=alow,
                ahigh=ahigh,
                shift=shift,
            ),
            ...,
            alow=alow,
            ahigh=ahigh,
            shift=shift,
        ),
        0,
        ...,
        alow=alow,
        ahigh=ahigh,
        shift=shift,
    )

    return uint128_from_high_low(xp, shigh, slow)


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_add[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    low = _uint128_low(xp, a) + _uint128_low(xp, b)
    carry = xp.astype(low < _uint128_low(xp, a), xp.uint64)
    high = _uint128_high(xp, a) + _uint128_high(xp, b) + carry
    return uint128_from_high_low(xp, high, low)


# https://github.com/krxecs/u128_c/blob/3df4364abc56f51990fb3af5949cf37783cbc25c/u128.h
def uint128_subtract[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    low = _uint128_low(xp, a) - _uint128_low(xp, b)
    borrow = xp.astype(low > _uint128_low(xp, a), xp.uint64)
    high = _uint128_high(xp, a) - _uint128_high(xp, b) - borrow
    return uint128_from_high_low(xp, high, low)


# https://github.com/silk-lang/silk/issues/2470#issue-6068944730
def _uint64_multiply_wide[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint64],
    b: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint128]:
    a_low = a & 0xFFFFFFFF
    a_high = a >> 32
    b_low = b & 0xFFFFFFFF
    b_high = b >> 32

    low_low = a_low * b_low
    low_high = a_low * b_high
    high_low = a_high * b_low
    high_high = a_high * b_high

    middle = (low_low >> 32) + (low_high & 0xFFFFFFFF) + (high_low & 0xFFFFFFFF)

    high = high_high + (low_high >> 32) + (high_low >> 32) + (middle >> 32)
    low = (middle << 32) | (low_low & 0xFFFFFFFF)

    return uint128_from_high_low(xp, high, low)


# https://github.com/silk-lang/silk/issues/2470#issue-6068944730
def uint128_multiply[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    a_low = _uint128_low(xp, a)
    a_high = _uint128_high(xp, a)
    b_low = _uint128_low(xp, b)
    b_high = _uint128_high(xp, b)

    low_low_full = _uint64_multiply_wide(xp, a_low, b_low)
    low_high_low = a_low * b_high
    high_low_low = a_high * b_low

    middle_low = _uint128_high(xp, low_low_full) + low_high_low + high_low_low

    low_high = middle_low
    low_low = _uint128_low(xp, low_low_full)

    return uint128_from_high_low(xp, low_high, low_low)


def uint128_stack[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    arrays: list[ShapedArray[S, D, uint128]] | tuple[ShapedArray[S, D, uint128], ...],
) -> ShapedArray[tuple[int, Unpack[S]], D, uint128]:  # type: ignore[valid-type] # noqa: UP044
    return _ShapedArrayUint128.mark(
        xp.stack([_ShapedArrayUint128.unmark(a) for a in arrays], axis=1)
    )
