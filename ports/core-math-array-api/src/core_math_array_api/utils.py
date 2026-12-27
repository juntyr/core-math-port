import functools
from collections.abc import Callable
from types import EllipsisType
from typing import Protocol, runtime_checkable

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


# FIXME: https://github.com/34j/types-array-api/issues/504
@runtime_checkable
class ShapedArray[S: tuple[int, ...], D: Device, T: DType](Array[T, D], Protocol):
    @property
    def shape(self) -> S: ...


def array_namespace[S: tuple[int, ...], D: Device](
    *xs: ShapedArray[S, D, DType],
) -> ArrayNamespace[ShapedArray, DType, D]:
    return _array_namespace(*xs)


class Constant[T]:
    __slots__ = ("_make",)
    _make: Callable[[ArrayNamespace[ShapedArray, DType, Device], Device], T]

    def __init__(
        self, make: Callable[[ArrayNamespace[ShapedArray, DType, Device], Device], T]
    ) -> None:
        self._make = make

    @functools.cache  # noqa: B019
    def __call__[D: Device](
        self, xp: ArrayNamespace[ShapedArray, DType, D], device: D
    ) -> T:
        return self._make(xp, device)  # type: ignore

    @staticmethod
    def eval[D: Device](
        xp: ArrayNamespace[ShapedArray, DType, D],
        device: D,
        this: "Constant[T] | T",
    ) -> T:
        if isinstance(this, Constant):
            return this(xp, device)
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
    return apply_where(cond_, args, then_, fill_value=else_, kwargs=kwargs, xp=xp)  # type: ignore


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
    all_out_dtypes: list[DType] = []

    all_else_unwrapped: list = []
    if isinstance(else_, _marked_uint128):
        all_else_unwrapped.append(_uint128_high(xp, else_._array))
        all_else_unwrapped.append(_uint128_low(xp, else_._array))
    else:
        all_else_unwrapped.append(else_)

    j = 0
    for i, arg in enumerate([*args, *kwargs.values()]):
        is_out = False
        if isinstance(arg, list):
            (arg,) = arg
            all_out_args.append(i)
            is_out = True
        if isinstance(arg, _marked_uint128):
            high, low = _uint128_high(xp, arg._array), _uint128_low(xp, arg._array)
            all_args_unwrapped.append(high)
            all_args_unwrapped.append(low)
            all_uint128_args.append(i)
            if is_out:
                all_out_dtypes.append(high.dtype)
                all_out_dtypes.append(low.dtype)
                all_else_unwrapped.append(high)
                all_else_unwrapped.append(low)
                all_uint128_outs.append(j)
        else:
            all_args_unwrapped.append(arg)
            if is_out:
                all_out_dtypes.append(arg.dtype)  # type: ignore
                all_else_unwrapped.append(arg)
        if is_out:
            j += 1

    def then_wrapped(*args) -> ShapedArray[tuple[int, *S], D, T]:
        if len(args) == 0:
            some, subset, shape = None, slice(None), ()
        else:
            some = args[0]
            subset = slice(0, some.size // (1 + len(all_out_dtypes)))
            shape = some[subset].shape

        i = 0
        all_args = []
        while i < len(args):
            if len(all_args) in all_uint128_args:
                high, low = args[i][subset], args[i + 1][subset]
                arg = uint128_from_high_low(xp, high, low)
                i += 2
            else:
                arg = args[i][subset]
                i += 1
            if len(all_args) in all_out_args:
                arg = [arg]
            all_args.append(arg)

        out = then_(
            *args[:nargs],
            **{key: arg for key, arg in zip(args[nargs:], all_keys)},
            shape=shape,  # type: ignore
        )

        all_out_stack = []
        if out is None:
            if isinstance(else_, _marked_uint128):
                out = uint128_zero(xp, shape, device=else_._array.device)
                high, low = _uint128_high(xp, out), _uint128_low(xp, out)
                all_out_stack.append(high)
                all_out_stack.append(low)
                out_dtype = high.dtype
            else:
                out = xp.zeros(shape, dtype=else_.dtype, device=else_.device)
                all_out_stack.append(out)
                out_dtype = out.dtype
        else:
            all_out_stack.append(out)
            out_dtype = out.dtype
        assert all(dtype == out_dtype for dtype in all_out_dtypes)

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

        return xp.reshape(xp.stack(all_out_stack), (-1,))

    stacked_shape: tuple[int, ...] = xp.broadcast_shapes(  # type: ignore
        cond_.shape,
        *(arg.shape for arg in all_args_unwrapped),
        *(out.shape for out in all_else_unwrapped),
    )
    stacked_shape = (len(all_else_unwrapped), *stacked_shape)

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
    if isinstance(else_, _marked_uint128):
        high, low = outs[i], outs[i + 1]
        out = uint128_from_high_low(xp, high, low)
        i += 2
    else:
        out = outs[i]
        i += 1

    j = 0
    while i < len(outs):
        if j in all_uint128_outs:
            high, low = outs[i], outs[i + 1]
            oarg = uint128_from_high_low(xp, high, low)
            i += 2
        else:
            oarg = outs[i]
            i += 1
        k = all_out_args[j]
        if k < nargs:
            args[k][0] = oarg  # type: ignore
        else:
            kwargs[all_keys[k - nargs]][0] = oarg  # type: ignore
        j += 1

    return out  # type: ignore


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
    return apply_where(cond_, args, then_, else_, kwargs=kwargs, xp=xp)  # type: ignore


def _apply_where_else_fill[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond: ShapedArray[S, D, bool],
    then: Callable[P, ShapedArray[S, D, T]],
    fill: ShapedArray[tuple[()], D, T] | complex,
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    return apply_where(cond, args, then, fill_value=fill, kwargs=kwargs, xp=xp)  # type: ignore


def _apply_where_else_fill_with_out[S: tuple[int, ...], D: Device, T: DType, **P](
    xp: ArrayNamespace[ShapedArray, DType, D],
    cond_: ShapedArray[S, D, bool],
    then_: Callable[P, ShapedArray[S, D, T]],
    fill_: ShapedArray[tuple[()], D, T] | complex,
    _ellipsis: EllipsisType,
    *args: P.args,
    **kwargs: P.kwargs,
) -> ShapedArray[S, D, T]:
    all_out_dtypes: list[DType] = []
    all_out_args: list[int] = []
    all_out_kwargs: list[str] = []

    args_ = []
    for i, arg in enumerate(args):
        if isinstance(arg, list):
            (arg,) = arg
            all_out_dtypes.append(arg.dtype)
            all_out_args.append(i)
        args_.append(arg)

    kwargs_ = {}
    for key, arg in kwargs.items():
        if key == "shape":
            continue
        if isinstance(arg, list):
            (arg,) = arg
            all_out_dtypes.append(arg.dtype)
            all_out_kwargs.append(key)
        kwargs_[key] = arg

    def then_wrapped(*args, **kwargs) -> ShapedArray[tuple[int, *S], D, T]:
        some = None
        for arg in args:
            some = arg
        for arg in kwargs.values():
            some = arg
        subset = (
            slice(None)
            if some is None
            else slice(0, some.size // (1 + len(all_out_dtypes)))
        )

        args = tuple(
            [arg[subset]] if i in all_out_args else arg[subset]
            for i, arg in enumerate(args)
        )
        kwargs = {
            key: ([arg[subset]] if key in all_out_kwargs else arg[subset])
            for key, arg in kwargs.items()
        }

        out = then_(*args, **kwargs, shape=() if some is None else some[subset].shape)  # type: ignore

        if out is None:
            if isinstance(fill_, int | float | complex):
                if len(all_out_dtypes) == 0:
                    out = xp.asarray(fill_)
                elif len(all_out_args) > 0:
                    out = xp.broadcast_to(
                        xp.asarray(
                            fill_,
                            dtype=args[all_out_args[0]][0].dtype,
                        ),
                        args[all_out_args[0]][0].shape,
                    )
                else:
                    out = xp.broadcast_to(
                        xp.asarray(
                            fill_,
                            dtype=kwargs[all_out_kwargs[0]][0].dtype,
                        ),
                        kwargs[all_out_kwargs[0]][0].shape,
                    )
            else:
                out = xp.zeros((), dtype=fill_.dtype, device=fill_.device)

        assert all(dtype == out.dtype for dtype in all_out_dtypes)

        return xp.reshape(
            xp.stack(
                [
                    out,
                    *[arg[0] for i, arg in enumerate(args) if i in all_out_args],
                    *[arg[0] for key, arg in kwargs.items() if key in all_out_kwargs],
                ]
            ),
            (-1,),
        )

    stacked_shape = xp.broadcast_shapes(
        cond_.shape,
        *([] if isinstance(fill_, int | float | complex) else [fill_.shape]),
        *(arg.shape for arg in args_),
        *(arg.shape for arg in kwargs_.values()),
    )
    stacked_shape = (1 + len(all_out_dtypes), *stacked_shape)

    out, *outs = xp.unstack(
        _apply_where(
            xp,
            xp.broadcast_to(cond_, stacked_shape),
            then_wrapped,
            xp.stack(
                [
                    xp.broadcast_to(
                        (
                            xp.asarray(
                                fill_,
                                dtype=(
                                    None
                                    if len(all_out_dtypes) == 0
                                    else all_out_dtypes[0]
                                ),
                            )
                            if isinstance(fill_, int | float | complex)
                            else fill_
                        ),
                        stacked_shape[1:],
                    ),
                    *[arg for i, arg in enumerate(args_) if i in all_out_args],
                    *[arg for key, arg in kwargs_.items() if key in all_out_kwargs],
                ]
            ),
            ...,
            *(xp.broadcast_to(arg, stacked_shape) for arg in args_),
            **{
                key: xp.broadcast_to(arg, stacked_shape) for key, arg in kwargs_.items()
            },
        )
    )  # type: ignore

    for i, arg in enumerate(args):
        if i in all_out_args:
            arg[0], *outs = outs  # type: ignore
    for key, arg in kwargs.items():
        if key in all_out_kwargs:
            arg[0], *outs = outs  # type: ignore

    assert len(outs) == 0

    return out  # type: ignore


def _assign_where[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
    b: ShapedArray[tuple[()], D, T],
) -> ShapedArray[S, D, T]:
    return at(a, cond).set(b, xp=xp)  # type: ignore


def _assign_multiply_where[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
    b: ShapedArray[tuple[()], D, T],
) -> ShapedArray[S, D, T]:
    return at(a, cond).multiply(b, xp=xp)  # type: ignore


def _assign_pre_decrement[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
) -> ShapedArray[S, D, T]:
    return at(a, cond).subtract(1, xp=xp)  # type: ignore


def _assign_pre_increment[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    cond: ShapedArray[S, D, bool],
) -> ShapedArray[S, D, T]:
    return at(a, cond).add(1, xp=xp)  # type: ignore


def _cast_bool[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, T]
) -> ShapedArray[S, D, bool]:
    assert xp.isdtype(x.dtype, xp.bool)
    return x  # type: ignore


def _index_array[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[int], D, T],
    index: ShapedArray[S, D, usize],
) -> ShapedArray[S, D, T]:
    return x[index]  # type: ignore


def _index_array_uint128[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[int], D, uint128],
    index: ShapedArray[S, D, usize],
) -> ShapedArray[S, D, uint128]:
    return x[:, index]  # type: ignore


def _frexp_exp_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[S, D, uint32],
) -> ShapedArray[S, D, uint32]:
    frexp = xp.frexp  # type: ignore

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
    ldexp = xp.ldexp  # type: ignore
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
    bitwise_count = xp.bitwise_count  # type: ignore
    return xp.astype(bitwise_count(x), xp.uint32)


def _float16(xp: ArrayNamespace) -> float16:
    return xp.float16  # type: ignore


def _view_uint16_as_float16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint16]
) -> ShapedArray[S, D, float16]:
    view = x.view  # type: ignore
    return view(_float16(xp))


def _view_float16_as_uint16[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float16]
) -> ShapedArray[S, D, uint16]:
    view = x.view  # type: ignore
    return view(xp.uint16)


def _view_float32_as_uint32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float32]
) -> ShapedArray[S, D, uint32]:
    view = x.view  # type: ignore
    return view(xp.uint32)


def _view_uint32_as_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint32]
) -> ShapedArray[S, D, float32]:
    view = x.view  # type: ignore
    return view(xp.float32)


def _view_float64_as_uint64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, float64]
) -> ShapedArray[S, D, uint64]:
    view = x.view  # type: ignore
    return view(xp.uint64)


def _view_uint64_as_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], x: ShapedArray[S, D, uint64]
) -> ShapedArray[S, D, float64]:
    view = x.view  # type: ignore
    return view(xp.float64)


def _fmin[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    b: ShapedArray[S, D, T],
) -> ShapedArray[S, D, T]:
    fmin = xp.fmin  # type: ignore
    return fmin(a, b)


def _fmax[S: tuple[int, ...], D: Device, T: DType](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, T],
    b: ShapedArray[S, D, T],
) -> ShapedArray[S, D, T]:
    fmax = xp.fmax  # type: ignore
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
    exp2 = xp.exp2  # type: ignore
    return exp2(x)


@functools.cache
def _exp2_const_float64[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    device: D,
    e: int,
) -> ShapedArray[tuple[()], D, float64]:
    return _exp2_float64(xp, xp.asarray(e, dtype=xp.float64, device=device))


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

    # (c-e): odd-round the intermediate error result
    err = _odd_rounded_add_float64(xp, ab_err, abc_err)

    # (c-e): multiply the smallest-representable normalised value by our avoid-
    # subnormal bias; any (biased) value below this will go subnormal
    subnorm_threshold = (
        _exp2_const_float64(xp, test_result.device, -1022) * avoid_subnormal_bias
    )

    # (c-d): half of subnorm_threshold; any value between subnorm_threshold and
    # one_bit_subnormal_threshold will only lose a single bit of precision
    # when the bias is removed, which requires some extra care
    one_bit_subnormal_threshold = subnorm_threshold * 0.5

    # (c-d)
    final_sum, final_sum_err = _add_with_error_float64(xp, abc, err)

    # (c): split into halves
    rh, rl = _split_float64(xp, final_sum)

    # (c): add the error term into the LOW part of our split value
    rl = _odd_rounded_add_float64(xp, rl, final_sum_err)

    # (c): divide out the bias from both halves (which will cause rl to
    # round to its final, correctly-rounded value) then sum them
    # together (which is perfectly representable)
    rh /= bias
    rl /= bias

    # (d): for more-than-one-bit subnormals, we do an odd-rounded addition
    # of the error term and then divide out the bias, doing full
    # rounding just once
    final_sum = _round_to_odd_float64(xp, final_sum, final_sum_err)

    return xp.where(
        # check for infinity or NaN
        ~xp.isfinite(abc),
        xp.where(
            xp.isinf(c) & xp.isfinite(a) & xp.isfinite(b),
            # handle the case of "a multiply of two finite values hit infinity
            # even *with* the bias, but c is the opposite infinity" case and
            # return the correct result of "c"
            c,  # (a)
            # otherwise just return the infinity or Nan directly
            abc,  # (b)
        ),
        xp.where(
            (bias == avoid_subnormal_bias) & (xp.abs(abc) < subnorm_threshold),
            xp.where(
                xp.abs(final_sum) >= one_bit_subnormal_threshold,
                rh + rl,  # (c)
                final_sum / bias,  # (d)
            ),
            # not subnormal, so we can calculate our final result normally and un-
            # bias the result
            (abc + err) / bias,  # (e)
        ),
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


def uint128_from_high_low[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    h: ShapedArray[S, D, uint64],
    l: ShapedArray[S, D, uint64],
) -> ShapedArray[S, D, uint128]:
    return xp.stack((h, l), axis=0)


def _uint128_low[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint64]:
    return a[1]  # type: ignore


def _uint128_high[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint64]:
    return a[0]  # type: ignore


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
        xp.asarray(-1, dtype=xp.uint64, device=a.device),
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
        xp.asarray(-1, dtype=xp.uint64, device=a.device),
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
    return a & b


def uint128_bitwise_or[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return a | b


def uint128_bitwise_xor[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
    b: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return a ^ b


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


class _marked_uint128[S: tuple[int, ...], D: Device]:
    __slots__: tuple[str, ...] = ("_array",)
    _array: ShapedArray[S, D, uint128]

    def __init__(self, a: ShapedArray[S, D, uint128]) -> None:
        self._array = a


def _mark_uint128[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    a: ShapedArray[S, D, uint128],
) -> ShapedArray[S, D, uint128]:
    return _marked_uint128(a)  # type: ignore
