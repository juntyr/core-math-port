# Correctly-rounded Euclidean distance function (hypot) for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/c765931fb285b2f5143556ccfb19c711f4bf3272/src/binary16/hypot/hypotf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["hypot"]

from .. import _utils


def is_qnan[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    u: _utils.ShapedArray[Shape, Device, _utils.uint16],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    u = _utils._copy_array(xp, u)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    out = xp.astype(
        _utils._cast_bool(
            xp,
            (xp.full(shape, 32256, dtype=xp.int32, device=device))
            <= (
                (xp.astype(u, xp.int32))
                & (xp.full(shape, 32767, dtype=xp.int32, device=device))
            ),
        ),
        xp.int32,
    )
    return out
    return out


def is_inf[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    u: _utils.ShapedArray[Shape, Device, _utils.uint16],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    u = _utils._copy_array(xp, u)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    out = xp.astype(
        (
            _utils._cast_bool(
                xp,
                (xp.astype(u, xp.int32))
                == (xp.full(shape, 31744, dtype=xp.int32, device=device)),
            )
        )
        | (
            _utils._cast_bool(
                xp,
                (xp.astype(u, xp.int32))
                == (xp.full(shape, 64512, dtype=xp.int32, device=device)),
            )
        ),
        xp.int32,
    )
    return out
    return out


def hypot[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
    y: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded Euclidean distance function (hypot) for binary16 value."""
    xp = _utils.array_namespace(x, y)
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = hypot_impl(xp, shape, device, x, y)
    return out


def hypot_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
    y: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    sx: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    sx = x
    sy: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    sy = y
    tx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tx = xp.astype(x, xp.float64)
    ty: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ty = xp.astype(y, xp.float64)
    ret: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ret = xp.sqrt(((tx) * (tx)) + ((ty) * (ty)))
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        impure: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sx: is_inf(
                xp, shape, device, _utils._view_float16_as_uint16(xp, sx)
            ),
            impure,
            ...,
            shape=shape,
            sx=sx,
        )
        impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sy: is_qnan(
                xp, shape, device, _utils._view_float16_as_uint16(xp, sy)
            ),
            impure_0,
            ...,
            shape=shape,
            sy=sy,
        )
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure, impure_0: (
                (
                    _utils._cast_bool(
                        xp,
                        (impure) != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            impure=impure,
            impure_0=impure_0,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, tx: xp.astype((tx) * (tx), _utils._float16(xp)),
                out,
                ...,
                shape=shape,
                tx=tx,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sy: is_inf(
                xp, shape, device, _utils._view_float16_as_uint16(xp, sy)
            ),
            impure_0_1,
            ...,
            shape=shape,
            sy=sy,
        )
        impure_0_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sx: is_qnan(
                xp, shape, device, _utils._view_float16_as_uint16(xp, sx)
            ),
            impure_0_0,
            ...,
            shape=shape,
            sx=sx,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1, impure_0_0: (
                (
                    _utils._cast_bool(
                        xp,
                        (impure_0_1)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (impure_0_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0,
            ...,
            shape=shape,
            impure_0_1=impure_0_1,
            impure_0_0=impure_0_0,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ty: xp.astype((ty) * (ty), _utils._float16(xp)),
                out,
                ...,
                shape=shape,
                ty=ty,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ret: xp.astype(ret, _utils._float16(xp)),
            out,
            ...,
            shape=shape,
            ret=ret,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
